import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.filmcraft_timeline import Timeline, T, param, relocate, stage


class FilmCraftTests(unittest.TestCase):
    def test_native_keyframes_and_static_motion(self):
        params = {'position':{'value':{'Vec2':{}}}}
        param(params, 'position', [(0,(0,0)),(23,(50,60))])
        key = params['position']['keyframes'][-1]
        self.assertEqual(key['time'],23*T)
        self.assertEqual(key['value']['Vec2'],{'x':50,'y':60})
        param(params,'position',[(0,(10,10)),(5,(10,10))])
        self.assertNotIn('keyframes', params['position'])

    def test_no_overwrites_or_lane_collisions(self):
        t = Timeline.__new__(Timeline)
        t.data = {}
        t.tracks = {'V1':{'items':[dict(start=i,duration=3,name='cut') for i in [2,0]]}}
        with TemporaryDirectory() as td:
            out = Path(td)/'test.fcproj'
            with self.assertRaisesRegex(ValueError, 'Overlap'):
                t.save(out)
            t.tracks['V1']['items'][1]['start'] = 3
            t.save(out)
            with self.assertRaises(FileExistsError):
                t.save(out)

    def test_relocation_keeps_source_layout(self):
        with TemporaryDirectory() as td:
            base = Path(td)
            src = base/'Sources'/'image.png'
            src.parent.mkdir()
            src.touch()
            project = base/'a.fcproj'
            project.write_text(json.dumps({'project':{'items':{'1':{'kind':{'Media':{
                'media':{'File':{'path':str(src)}}}}}}}}))
            target = base/'Delivery'/'film.fcproj'
            copy = json.loads(relocate(project,target))
            path = copy['project']['items']['1']['kind']['Media']['media']['File']['path']
            self.assertEqual(Path(path),target.parent.resolve()/'Sources'/'image.png')
            staged = base/'stage'
            stage(project,staged,target.parent)
            self.assertTrue((staged/'Sources'/'image.png').is_file())
            self.assertEqual(copy,json.loads((staged/'a.fcproj').read_text()))
            with self.assertRaises(FileExistsError):
                stage(project,staged,target.parent)
            src.unlink()
            with self.assertRaises(FileNotFoundError):
                relocate(project,target)
