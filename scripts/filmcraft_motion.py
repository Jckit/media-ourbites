"""Editable secondary motion on an existing FilmCraft 15 sequence. Frames are absolute."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
if __package__:
    from .filmcraft_timeline import T, batch, param
else:
    from filmcraft_timeline import T, batch, param


def ease(mode, u):
    if mode == 'travel':
        return u*u*u*(10 + u*(-15 + 6*u))
    if mode == 'land':
        return 1-(1-u)**3
    if mode == 'leave':
        return u**3
    if mode == 'glide':
        return u*u*(3-2*u)
    if mode == 'linear':
        return u
    raise ValueError(mode)


def tween(points):
    """First (frame, value), then (frame, value, easing[, quadratic control point]).
    Preserve endpoints. Only sample active travel, never turn a hold into extra keys.
    """
    t, a = points[0]
    yield t, a
    for end, b, mode, *control in points[1:]:
        if end <= t:
            raise ValueError('Non-increasing frames')
        if a != b and (mode != 'linear' or control):
            av, bv = (a,b) if isinstance(a,tuple) else ((a,),(b,))
            if len(av)!=len(bv):
                raise ValueError('Pose dimensions differ')
            bend = control[0] if control else None
            if bend is not None and (len(av)!=2 or len(bend)!=2):
                raise ValueError('Use an XY control point')
            # Short moves need frame precision, long travels need editable handles.
            stride = 1 if end-t<=10 else 2 if end-t<=30 else 4
            for f in range(t+stride,end,stride):
                u = ease(mode,(f-t)/(end-t))
                v = tuple(x+(y-x)*u if bend is None else
                          (1-u)**2*x+2*u*(1-u)*bend[i]+u*u*y
                          for i,(x,y) in enumerate(zip(av,bv)))
                yield f, v if isinstance(a,tuple) else v[0]
        yield end,b
        t,a=end,b


def settled_poses(start, stop, rest, *, enter=None, leave=None):
    """Fixed framing with optional (duration, dx, dy) moves. Stop is exclusive.

    Rest is a Timeline.visual pose without the frame. Use identical offsets on
    registered layers. Recorded action continues inside the fixed aperture.
    """
    if not (0 <= start < stop and len(rest) in (3, 4, 5) and rest[2] > 0):
        raise ValueError('Expected a positive clip span and a visible rest pose')
    for move in (enter, leave):
        if move is not None and (len(move) != 3 or type(move[0]) is not int or
                                 move[0] <= 0 or tuple(move[1:]) == (0, 0)):
            raise ValueError('Use (positive frame count, dx, dy) or omit the move')
    first = start + (enter[0] if enter else 0)
    last = stop - 1 - (leave[0] if leave else 0)
    if first > last:
        raise ValueError('Travel consumes the reading hold')
    x, y, *fixed = rest
    path = [(start, (x, y))]
    if enter:
        path = [(start, (x + enter[1], y + enter[2])), (first, (x, y), 'land')]
    if leave:
        if last > first:
            path.append((last, (x, y), 'linear'))
        path.append((stop-1, (x + leave[1], y + leave[2]), 'leave'))
    return [(f, *xy, *fixed) for f, xy in tween(path)]


def check_reading_hold(clip, start, stop):
    """Reject transform drift in a declared [start, stop) interval of a native clip.

    A pair of different linear keys can span the whole hold with no keys inside.
    Check intersecting segments in source time. This does not inspect baked pixels.
    """
    if not clip['start'] <= start*T < stop*T <= clip['start'] + clip['duration']:
        raise ValueError('Hold outside clip')
    offset = clip['source_in'] - clip['start']
    left, right = start*T + offset, (stop-1)*T + offset
    for effect in clip['effects']:
        if effect['effect'] not in ('motion', 'rounded_crop', 'opacity'):
            continue
        for field, p in effect['params'].items():
            keys = p.get('keyframes', [])
            for a, b in zip(keys, keys[1:]):
                if a['time'] >= right or b['time'] <= left:
                    continue
                if a['interp'] != 'Linear' or a['value'] != b['value']:
                    raise ValueError(f"{clip['name']}: {field} not locked at {start}–{stop-1}")


class MotionEdit:
    """Modify only named clips. Protect all sound and type tracks during assembly."""
    def __init__(self, path, protected=()):
        self.file = path
        self.data = json.loads(path.read_text(encoding='utf8'))
        p = self.data
        if p['schema_version']!=15:
            raise ValueError('Unknown schema')
        self.items = p['project']['items']
        self.seq = self.items[str(p['view']['active_sequence'])]['kind']['Sequence']
        if self.seq['settings']['frame_rate'] != {'num':30,'den':1}:
            raise ValueError('Expect 30 fps')
        self.tracks = self.seq['video_tracks']
        self.protected = set(protected)
        self.original = self.snapshot()
        self.by_id = {c['id']:c for t in self.tracks if t['name'] not in self.protected
                      for c in t['items']}
        self.defaults = {}

    def snapshot(self):
        return deepcopy([self.seq['audio_tracks'],[t for t in self.tracks if t['name'] in self.protected]])

    def find(self, lane, name, index=0):
        hits = [c for c in self.tracks[lane-1]['items'] if c['name']==name and c['id'] in self.by_id]
        if index>=len(hits):
            raise ValueError(f'No editable V{lane} clip {name} #{index}')
        return hits[index]

    def presets(self, names, sample):
        with TemporaryDirectory(dir=Path.cwd()) as temp:
            raw = batch(Path(temp)/'defaults.fcproj',
                        [('effects.apply',dict(clips=[sample['id']],effect=n)) for n in names],self.file)
            seq = raw['project']['items'][str(raw['view']['active_sequence'])]['kind']['Sequence']
            item = next(c for t in seq['video_tracks'] for c in t['items'] if c['id']==sample['id'])
            self.defaults = {e['effect']:e for e in item['effects'] if e['effect'] in names}
            if set(names) != set(self.defaults):
                raise ValueError('Missing native effect')

    def key(self,c,field,points,effect='motion'):
        if c['id'] not in self.by_id:
            raise ValueError('Protected clip')
        e = next((e for e in c['effects'] if e['effect']==effect), None)
        if e is None:
            e=deepcopy(self.defaults[effect])
            c['effects'].insert(0,e)
        if points[0][0]*T<c['start'] or points[-1][0]*T>c['start']+c['duration']:
            raise ValueError((c['name'],field,points))
        keys=[(f+(c['source_in']-c['start'])//T,v) for f,v in tween(points)]
        param(e['params'],field,keys)

    def pose(self,c,*poses):
        """(frame,x,y,width,angle[,curve[,path control]]). Opacity is independent."""
        item = self.items[str(c['item'])]['kind']
        w = item['Media']['info']['video']['width'] if 'Media' in item else 1080
        for field, read in [('position',lambda p:p[1:3]),('rotation',lambda p:p[4]),
                            ('scale',lambda p:p[3]*100/w)]:
            keys = [(poses[0][0],read(poses[0]))]
            for p in poses[1:]:
                curve = p[5] if len(p)>5 else 'linear'
                control = p[6:] if field=='position' else ()
                keys.append((p[0],read(p),curve,*control))
            self.key(c,field,keys)
        self.key(c,'opacity',[(poses[0][0],100)],'opacity')

    def save(self,target):
        if self.snapshot()!=self.original:
            raise ValueError('Protected track changed')
        for t in self.tracks:
            end=0
            for c in t['items']:
                if c['start']<end or c['duration']<=0:
                    raise ValueError(f"Overlap or empty clip {c['name']}")
                end=c['start']+c['duration']
        with target.open('x',encoding='utf8') as out:
            json.dump(self.data,out,indent=2)
