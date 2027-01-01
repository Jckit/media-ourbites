import unittest

from scripts.filmcraft_motion import ease, tween, MotionEdit, T


class MotionTests(unittest.TestCase):

    def test_settled_poses_keep_registered_layers_still(self):
        from scripts.filmcraft_motion import settled_poses
        self.assertEqual(settled_poses(2, 20, (50, 20, 100)), [(2, 50, 20, 100)])
        def layer(x):
            return settled_poses(20, 60, (x, 20, 100, 84, -3),
                                 enter=(10, 800, 0), leave=(8, 0, -400))
        poses = layer(50)
        self.assertEqual([p[0] for p in poses if p[1:3] == (50, 20)], [30, 51])
        self.assertEqual(poses[-1], (59, 50, -380, 100, 84, -3))
        for a,b in zip(poses, layer(110)):
            self.assertAlmostEqual(b[1]-a[1], 60)
            self.assertEqual(a[2:], b[2:])
        with self.assertRaises(ValueError):
            settled_poses(0, 8, (10, 20, 1), enter=(8, 0, 40))

    def test_reading_hold_checks_interpolation_and_source_in(self):
        from scripts.filmcraft_motion import check_reading_hold
        def key(f,x):
            return dict(time=f*T,value={'Float':x},interp='Linear')
        keys = [key(30, 80),key(40, 100),key(55, 100),key(60, 120)]
        c = dict(name='Body',start=100*T,source_in=30*T,duration=31*T,
                 effects=[dict(effect='motion',params=dict(scale=dict(keyframes=keys)))])
        check_reading_hold(c, 110, 126)
        for span in [(109, 120), (118, 127), (101, 109), (100, 132)]:
            with self.assertRaises(ValueError):
                check_reading_hold(c, *span)
        keys.insert(2, key(48, 101))
        with self.assertRaisesRegex(ValueError, 'Body: scale'):
            check_reading_hold(c, 110, 126)

    def test_curves_keep_cue_frames(self):
        for mode in ('travel','glide','land','leave','linear'):
            keys = list(tween([(200,0),(216,100,mode),(271,100,'glide')]))
            self.assertEqual(keys[0],(200,0))
            self.assertEqual(keys[-2:],[(216,100),(271,100)])
            self.assertEqual(keys,sorted(set(keys)))
            self.assertTrue(all(0 <= v <= 100 for _,v in keys))
        self.assertGreater(ease('land',.5),ease('leave',.5))

    def test_arc_is_not_a_straight_segment(self):
        path=dict(tween([(0,(0,0)),(10,(100,0),'glide',(50,40))]))
        self.assertEqual(path[5],(50,20))
        self.assertEqual(path[10],(100,0))
        with self.assertRaises(ValueError):
            list(tween([(0,3),(0,6,'glide')]))

    def test_trimmed_native_time_and_protection(self):
        edit=MotionEdit.__new__(MotionEdit)
        c={'id':1,'name':'price','source_in':5*T,'start':9*T,'duration':15*T,
           'effects':[{'effect':'motion','params':{'scale':{'value':{'Float':100}}}}]}
        edit.by_id={1:c}
        edit.key(c,'scale',[(9,50),(20,100,'land')])
        keys=c['effects'][0]['params']['scale']['keyframes']
        self.assertEqual((keys[0]['time'],keys[-1]['time']),(5*T,16*T))
        with self.assertRaises(ValueError):
            edit.key(c,'scale',[(8,20)])
        edit.by_id={}
        with self.assertRaises(ValueError):
            edit.key(c,'scale',[(9,20)])
