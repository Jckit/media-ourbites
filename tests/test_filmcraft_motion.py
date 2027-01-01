import unittest

from scripts.filmcraft_motion import ease, tween, MotionEdit, T


class MotionTests(unittest.TestCase):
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
