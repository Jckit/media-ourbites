import unittest

from scripts.filmcraft_documentary import T, comparison_units, recut


class DocumentaryTests(unittest.TestCase):
    def setUp(self):
        self.keys=[dict(time=n*T) for n in (2,7,12,17,22)]
        self.clip=dict(name="Receipt.png",start=10*T,duration=20*T,source_in=2*T,
                       effects=[dict(params=dict(x=dict(keyframes=self.keys),y=dict(value=2)))])

    def test_graphic_keeps_source_offset_at_spoken_anchor(self):
        recut(self.clip,[(10,8),(20,14),(30,40)])
        self.assertEqual(self.clip['duration'],32*T)
        self.assertEqual([k['time']/T for k in self.keys],[2,5,8,21,34])

    def test_refuse_non_monotonic_and_missing_endpoints(self):
        for anchors in ([(10,5),(30,3)],[(11,5),(30,20)],[(10,5),(29,18)]):
            with self.assertRaises(ValueError):
                recut(self.clip,anchors)

    def test_reject_footage(self):
        self.clip['name']='Archive.MP4'
        with self.assertRaises(ValueError):
            recut(self.clip,[(10,0),(30,25)])

    def test_all_units_must_be_accounted_for(self):
        self.assertEqual(comparison_units(1350,25,18,3),54)
        for args in [(1351,25,18,3),(1350,25,17,3),(0,0,18,3)]:
            with self.assertRaises(ValueError):
                comparison_units(*args)

    def test_slide_keeps_insert_inside_bezel_and_preserves_pan(self):
        from scripts.filmcraft_documentary import slide_registered
        from scripts.filmcraft_motion import MotionEdit
        from scripts.filmcraft_timeline import param

        def layer(uid, start, stop, offset, keys):
            position=dict(position=dict(value=dict(Vec2=dict(x=0,y=0))))
            param(position,'position',keys)
            return dict(id=uid,start=start*T,duration=(stop-start)*T,source_in=offset*T,
                        effects=[dict(effect='motion',params=position)])

        frame=layer(1,10,31,0,[(0,(540,550))])
        film=layer(2,10,21,5,[(5,(482,550)),(15,(502,550))])
        next_film=layer(3,21,31,0,[(0,(490,550))])
        edit=MotionEdit.__new__(MotionEdit)
        edit.by_id={c['id']:c for c in [frame,film,next_film]}
        slide_registered(edit,[frame,film,next_film],
                         [(10,1000),(20,0,'travel'),(21,0,'linear'),(30,-1000,'travel')])
        def samples(c):
            pos=c['effects'][0]['params']['position']
            return {(k['time']-c['source_in']+c['start'])//T:k['value']['Vec2']['x']
                    for k in pos['keyframes']}
        bezel=samples(frame)
        self.assertEqual(bezel[10],1540)
        self.assertEqual(bezel[30],-460)
        for f,x in samples(film).items():
            self.assertAlmostEqual(bezel[f]-x,58-2*(f-10))
        for f,x in samples(next_film).items():
            self.assertAlmostEqual(bezel[f]-x,50)
