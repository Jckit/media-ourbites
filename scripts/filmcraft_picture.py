"""Frame archival media inside a stable FilmCraft aperture, independently of photo motion."""
if __package__:
    from .filmcraft_motion import MotionEdit,T,tween
    from .filmcraft_timeline import color
else:
    from filmcraft_motion import MotionEdit,T,tween
    from filmcraft_timeline import color


def framing(size, safe, window, focus):
    """Output native source crop percentages and transform. Reject uncovered scan edges.
    safe=(left,top,right,bottom) and focus=(x,y,push) in normalized source space.
    """
    iw,ih=size
    l,t,r,b=safe
    x,y,w,h=window
    fx,fy,z=focus
    if not (0<=l<r<=1 and 0<=t<b<=1 and l<=fx<=r and t<=fy<=b and
            1<=z<=2 and min(w,h,iw,ih)>0 and x>=0 and x+w<=1080 and y>=100 and y+h<=1370):
        raise ValueError(f'Unsafe archive framing {size} {safe} {window} {focus}')
    k=max(w/((r-l)*iw),h/((b-t)*ih))*z
    cw,ch=w/(iw*k),h/(ih*k)
    u=max(l,min(fx-cw/2,r-cw))
    v=max(t,min(fy-ch/2,b-ch))
    return dict(position=(x+(.5-u)*iw*k,y+(.5-v)*ih*k),scale=k*100,
                left=u*100,right=max(0,(1-u-cw)*100),top=v*100,bottom=max(0,(1-v-ch)*100))


class PictureEdit(MotionEdit):
    def reset(self,c,name):
        item=next(i for i in self.items.values() if i['name']==name)
        info=item['kind']['Media']['info']['video']
        c.update(item=item['id'],name=name,label=item['label'])
        c['effects']=[e for e in c['effects'] if e['effect'] in ('motion','opacity','time_remap')]
        start=c['start']//T
        self.key(c,'anchor',[(start,(info['width']/2,info['height']/2))])
        self.key(c,'rotation',[(start,0)])
        self.key(c,'opacity',[(start,100)],'opacity')
        return info['width'],info['height']

    def archive(self,c,name,safe,window,path,radius=38,edge=2.4,monochrome=True):
        size=self.reset(c,name)
        if path[0][0]*T!=c['start']:
            raise ValueError('Define the entry frame')
        samples=[(f,framing(size,safe,window,p)) for f,p in tween(path)]
        def keys(fn):
            return [(f,fn(row),*(['linear'] if i else [])) for i,(f,row) in enumerate(samples)]
        for field in ('position','scale','left','top','right','bottom'):
            effect='motion' if field in ('position','scale') else 'rounded_crop'
            self.key(c,field,keys(lambda row:row[field]),effect)
        self.key(c,'radius',keys(lambda row:radius*100/row['scale']),'rounded_crop')
        self.key(c,'border',keys(lambda row:edge*100/row['scale']),'rounded_crop')
        f=path[0][0]
        self.key(c,'border_color',[(f,color('C3AE87'))],'rounded_crop')
        if monochrome:
            for field,value in [('black',color('140E09')),('white',color('FFF4DF')),('amount',62)]:
                self.key(c,field,[(f,value)],'tint')
        return max(row['scale'] for _,row in samples)/100

    def contain_foreground(self,c,window,radius=38):
        """Keep existing linear, axis-aligned photo keys within the shared picture boundary."""
        x,y,w,h=window
        media=self.items[str(c['item'])]['kind']['Media']['info']['video']
        m=next(e['params'] for e in c['effects'] if e['effect']=='motion')
        times=[k['time'] for k in m['position']['keyframes']]
        if (times != [k['time'] for k in m['scale']['keyframes']] or
                m['rotation'].get('keyframes') or m['rotation']['value']['Float']!=0 or
                any(k['interp']!='Linear' for field in ('position','scale') for k in m[field]['keyframes'])):
            raise ValueError('This matte requires paired linear position and size keys, without rotation.')
        rows=[]
        for pk,sk in zip(m['position']['keyframes'],m['scale']['keyframes']):
            f=(pk['time']+c['start']-c['source_in'])//T
            center=pk['value']['Vec2']
            rows.append((f,(center['x'],center['y'],sk['value']['Float']/100)))
        points=[]
        for i, (f,pose) in enumerate(rows):
            if i:
                a,ap=rows[i-1]
                for n in range(a+1,f,2 if f-a<24 else 8):
                    points.append((n,tuple(v+(b-v)*(n-a)/(f-a) for v,b in zip(ap,pose))))
            points.append((f,pose))
        crops={field:[] for field in ('left','right','bottom','radius')}
        for f,(cx,cy,k) in points:
            iw,ih=media['width']*k, media['height']*k
            for field,value in [('left',(x-cx)/iw+.5),('right',(cx-x-w)/iw+.5),
                                ('bottom',(cy-y-h)/ih+.5),('radius',radius/k)]:
                crops[field].append((f,value if field=='radius' else min(100,max(0,value*100)),
                                     *(['linear'] if crops[field] else [])))
        for field,values in crops.items():
            self.key(c,field,values,'rounded_crop')
