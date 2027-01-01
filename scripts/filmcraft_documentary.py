"""Opt-in cue edits on existing native sequences. Ticks are source-relative in effects."""
from copy import deepcopy
from bisect import bisect_right
if __package__:
    from .filmcraft_timeline import Timeline, T
else:
    from filmcraft_timeline import Timeline, T


def resume(edit, frames, visual, text, sound):
    timeline=Timeline.__new__(Timeline)
    timeline.seq, timeline.data, timeline.frames=edit.seq,edit.data,frames
    timeline.project=edit.data['project']
    timeline.tracks={f'{prefix}{idx}':track for prefix,kind in [('V','video'),('A','audio')]
                     for idx,track in enumerate(edit.seq[kind+'_tracks'],1)}
    timeline.templates=deepcopy([visual,text,sound])
    media=[i for i in edit.items.values() if 'Media' in i['kind']]
    timeline.media={i['name']:i for i in media}
    if len(media)!=len(timeline.media):
        raise ValueError('Ambiguous media names')
    return timeline


def recut(c, anchors):
    """Move graphic beat boundaries and their keys together. Never stretch captured audio/video."""
    old,new=zip(*anchors)
    if (len(old)<2 or new[0]<0 or any(b<=a for xs in (old,new) for a,b in zip(xs,xs[1:]))
        or old[0]*T!=c['start'] or old[-1]*T!=c['start']+c['duration']
        or c['name'].lower().endswith(('.wav','.mov','.mp4','.mp3','.m4a','.webm'))):
        raise ValueError(f"Bad graphic anchors on {c['name']}")
    for effect in c['effects']:
        for param in effect['params'].values():
            for k in param.get('keyframes',[]):
                f=(k['time']-c['source_in'])/T+old[0]
                i=max(0,min(len(old)-2,bisect_right(old,f)-1))
                u=(f-old[i])/(old[i+1]-old[i])
                k['time']=c['source_in']+round((new[i]-new[0]+u*(new[i+1]-new[i]))*T)
    c.update(start=new[0]*T,duration=(new[-1]-new[0])*T)


def comparison_units(total,price,columns,rows):
    """One unit equals one entire price. Reject rounded or mismatched visual multiples."""
    if min(total,price,columns,rows)<=0 or total!=price*columns*rows:
        raise ValueError('Use a proportional graphic for fractional comparisons')
    return columns*rows

def slide_registered(edit, clips, path):
    """Apply one horizontal move to registered footage and overlay, preserving the inner pan."""
    if __package__:
        from .filmcraft_motion import tween
    else:
        from filmcraft_motion import tween
    samples=list(tween(path))
    def sample(points,f):
        if f<=points[0][0]: return points[0][1]
        for (start,a),(end,b) in zip(points,points[1:]):
            if f<=end: return a+(b-a)*(f-start)/(end-start)
        return points[-1][1]
    for c in clips:
        pos=next(e['params']['position'] for e in c['effects'] if e['effect']=='motion')
        kf=pos.get('keyframes',[])
        if any(k['interp']!='Linear' for k in kf):
            raise ValueError('Sample non-linear native camera moves first')
        start=c['start']//T
        stop=start+c['duration']//T
        xy=[((k['time']-c['source_in'])/T+start,k['value']['Vec2']) for k in kf]
        if not xy: xy=[(start,pos['value']['Vec2'])]
        coords=[[(time,p[axis]) for time,p in xy] for axis in ['x','y']]
        frames=sorted({start,stop-1}|{int(f) for f,_ in xy+samples if start<=f<stop})
        poses=[(f,(sample(coords[0],f)+sample(samples,f),sample(coords[1],f))) for f in frames]
        edit.key(c,'position',[poses[0]]+[(f,p,'linear') for f,p in poses[1:]])
