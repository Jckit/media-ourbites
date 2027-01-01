"""Layered 1080x1920/30 FilmCraft handoff. Let the installed engine probe all media."""
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

T = 254016000000 // 30
CLI = os.environ.get('FILMCRAFT_CLI', 'C:/Program Files/FilmCraft/filmcraft-cli.exe')


def batch(target, commands, source=None):
    args = [CLI, '--compact']
    if source:
        args += ['--project', str(source)]
    proc = subprocess.run(args + ['--save-as', str(target), 'run', '-'], text=True,
                          input=''.join(json.dumps(dict(id=k, params=v))+'\n' for k,v in commands),
                          capture_output=True, encoding='utf8')
    if proc.returncode:
        raise RuntimeError(proc.stderr + proc.stdout[-600:])
    data = json.loads(target.read_text(encoding='utf8'))
    if data['schema_version'] != 15:
        raise ValueError('Verify the new native project schema before writing clips')
    return data


def prepare(root, name, videos, sounds):
    """Import by bin. Generate current native clip defaults instead of shipping a template."""
    commands = [('file.newProject', dict(name=name))]
    # Allocate bins before imports. Imported media consumes IDs from the same counter.
    imports = []
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        files = sorted(str(f.resolve()) for f in folder.iterdir()
                       if f.suffix.lower() in {'.png','.jpg','.mp4','.wav','.mov','.jpeg'})
        if files:
            commands.append(('file.newBin',dict(name=folder.name)))
            imports.append(('file.import', dict(paths=files,bin=len(imports)+1)))
    commands.extend(imports)
    commands.append(('file.newSequence', dict(name=name,width=1080,height=1920,fps=30,
                                             video=videos,audio=sounds)))
    with TemporaryDirectory(dir=root.parent) as tmp:
        first = Path(tmp)/'bins.fcproj'
        raw = batch(first, commands)
        items = raw['project']['items']
        def first_id(suffix):
            return next(it['id'] for it in items.values() if it['name'].lower().endswith(suffix))
        return batch(Path(tmp)/'prototype.fcproj', [
            ('timeline.place',dict(item=first_id('.png'),track='V1',frame=0,audio=False)),
            ('timeline.place',dict(item=first_id('.wav'),track='A1',frame=0,video=False)),
            ('graphics.newText',dict(newClip=True,track=1,size=96,position=[540,960],
                                     font='Arial',fontStyle='Bold',seconds=2,text='Sample'))], first)


def param(params, name, pairs):
    kind = next(iter(params[name]['value']))
    def encode(v):
        return {kind: dict(x=v[0], y=v[1]) if kind == 'Vec2' else v}
    data = {'value': encode(pairs[0][1])}
    if any(v != pairs[0][1] for _,v in pairs):
        data['keyframes'] = [dict(time=f*T,value=encode(v),interp='Linear',
                                  in_influence=1/3,out_influence=1/3) for f,v in pairs]
    params[name] = data


def color(code):
    return [int(code[i:i+2],16)/255 for i in (0,2,4)] + [1.0]


class Timeline:
    def __init__(self, root, name, video, audio, frames):
        self.data = prepare(root, name, len(video), len(audio))
        self.frames = frames
        self.project = self.data['project']
        self.project['name'] = self.project['root']['name'] = name
        bins = [i['Bin'] for i in self.project['root']['children'] if 'Bin' in i]
        for folder in bins:
            if not folder['children']:
                raise ValueError(f"Unpopulated media bin: {folder['name']}")
        items = self.project['items'].values()
        self.media = {i['name']:i for i in items if 'Media' in i['kind']}
        if len(self.media) != sum('Media' in i['kind'] for i in items):
            raise ValueError('Media basenames must be unique across bins')
        seq = next(i for i in items if 'Sequence' in i['kind'])
        self.seq = seq['kind']['Sequence']
        self.data['view']['sequences'][str(seq['id'])] = dict(pps=20.,scroll=0.,v_scroll=0.,
            a_scroll=0.,video_track_h=36.,audio_track_h=40.)
        v,a = self.seq['video_tracks'],self.seq['audio_tracks']
        self.templates = [t['items'][0] for t in (v[0],v[1],a[0])]
        self.tracks = {}
        for prefix,tracks,names in [('V',v,video),('A',a,audio)]:
            for n,(track,title) in enumerate(zip(tracks,names),1):
                track.update(name=title,items=[])
                self.tracks[prefix+str(n)] = track

    def uid(self):
        uid = self.project['next_id']
        self.project['next_id'] += 1
        return uid

    def marker(self, f, title):
        self.seq['markers'].append(dict(id=self.uid(),start=f*T,duration=0,name=title,
                                         comment='',kind='Comment',color='Green'))

    def clip(self, track, file, start, end, source=0, title=None):
        if not (0 <= start < end <= self.frames and source >= 0):
            raise ValueError((track,title,start,end,source))
        audio = track.startswith('A')
        item = deepcopy(self.templates[2 if audio else int(file is None)])
        if file:
            media = self.media[file]
            info = media['kind']['Media']['info']
            if info['kind'] != 'Still' and (source+end-start)*T > info['duration']+T//20:
                raise ValueError(f'{file}: exceeds real media by {(source+end-start)-info["duration"]/T} frames')
            item.update(item=media['id'],label=media['label'])
        item.update(id=self.uid(),name=title or file,start=start*T,duration=(end-start)*T,
                    source_in=source*T,link=None,scale_to_frame=False)
        self.tracks[track]['items'].append(item)
        return item

    def visual(self, lane, file, poses, stop, source=0, title=None):
        """Absolute poses (frame, centre x, centre y, width px[, opacity %, rotation deg])."""
        start = poses[0][0]
        if sorted(set(p[0] for p in poses)) != [p[0] for p in poses] or poses[-1][0]>stop:
            raise ValueError((title,file,poses))
        clip = self.clip(f'V{lane}',file,start,stop,source,title)
        effects = {e['effect']:e['params'] for e in clip['effects']}
        size = self.media[file]['kind']['Media']['info']['video'] if file else dict(width=1080,height=1920)
        motion = effects['motion']
        w = size['width']
        param(motion,'anchor',[(0,(w/2,size['height']/2))])
        for key,fn in [('position',lambda p:p[1:3]),('scale',lambda p:p[3]*100/w),
                       ('rotation',lambda p:p[5] if len(p)>5 else 0),
                       ('opacity',lambda p:p[4] if len(p)>4 else 100)]:
            param(effects['opacity'] if key=='opacity' else motion,key,
                  [(p[0]-start+source,fn(p)) for p in poses])
        return effects

    def art(self,lane,name,poses,stop):
        return self.visual(lane,name+'.png',poses,stop)

    def bar(self,lane,name,x,y,widths,stop):
        """Grow to the right while keeping a fixed 28px height."""
        poses = [(f,x+w/2,y,w,a) for f,w,a in widths]
        motion = self.art(lane,name,poses,stop)['motion']
        param(motion,'uniform_scale',[(0,False)])
        motion['scale_width'] = motion['scale']
        h = self.media[name+'.png']['kind']['Media']['info']['video']['height']
        param(motion,'scale',[(0,2800/h)])

    def text(self,lane,text,size,ink,poses,stop,font='Arial',style='Bold',edge=0):
        graphic = self.visual(lane,None,poses,stop,title=text)['graphic_text']
        for k,v in dict(text=text,size=size,font=font,font_style=style,align=1,position=(540,960),
                        fill_color=color(ink),stroke=bool(edge),stroke_width=edge,
                        stroke_color=color('061519'),shadow=bool(edge),shadow_distance=4,
                        shadow_blur=10).items():
            param(graphic,k,[(0,v)])

    def sound(self,lane,name,frame,gain=0):
        file = name+'.wav'
        duration = self.media[file]['kind']['Media']['info']['duration']//T
        self.clip(f'A{lane}',file,frame,frame+duration)['gain_db'] = gain

    def captions(self, motion, live, movie, phrases):
        self.tracks[f'V{live}']['enabled'] = False
        cursor = 0
        for p in phrases:
            if p['start'] < cursor or p['stop'] - p['start'] < 2 or not all(p['rows']):
                raise ValueError(f"Invalid caption {p}")
            cursor = p['stop']
            start,end = p['start'],p['stop']
            text = '\n'.join(p['rows'])
            self.visual(motion,movie,[(start,540,1520,1080)],end,start,'Motion / '+text)
            size = min(78,1450//max(map(len,p['rows'])))
            y = 1610-(len(p['rows'])-1)*size
            self.text(live,text,size,'FFF7E2',[(start,540,y+14,1040),(start+2,540,y,1080)],
                      end,'Barlow Condensed','ExtraBold Italic',5)

    def save(self,path):
        for lane,track in self.tracks.items():
            items = track['items']
            items.sort(key=lambda i:i['start'])
            for a,b in zip(items,items[1:]):
                if a['start']+a['duration'] > b['start']:
                    raise ValueError(f"Overlap {lane}: {a['name']} and {b['name']}")
        with path.open('x',encoding='utf8') as output:
            json.dump(self.data,output,indent=2)


def relocate(project_file, target_file):
    """Return UTF-8 project contents with relative media layout preserved at a new root."""
    data = json.loads(project_file.read_text(encoding='utf8'))
    for item in data['project']['items'].values():
        if 'Media' in item['kind']:
            media = item['kind']['Media']['media']['File']
            src = Path(media['path']).resolve(strict=True)
            relative = src.relative_to(project_file.parent.resolve())
            media['path'] = str(target_file.parent.resolve()/relative)
    return json.dumps(data,indent=2)


def stage(project_file, staging, destination):
    """Stage only referenced local media. Never copy a review pack or overwrite a live edit."""
    import shutil
    target = destination/project_file.name
    contents = relocate(project_file,target)
    staging.mkdir(parents=True,exist_ok=False)
    for item in json.loads(contents)['project']['items'].values():
        if 'Media' in item['kind']:
            media = item['kind']['Media']['media']['File']
            relative = Path(media['path']).relative_to(destination.resolve())
            path = staging/relative
            path.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(project_file.parent/relative,path)
    (staging/project_file.name).write_text(contents,encoding='utf8')
