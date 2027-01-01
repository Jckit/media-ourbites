import unittest

from scripts.filmcraft_picture import framing


class PictureDirectionTests(unittest.TestCase):
    def test_motion_stays_inside_clean_scan_and_keeps_fixed_aperture(self):
        for size in [(1024,781),(2600,1960),(1350,2048)]:
            safe=(.06,.08,.94,.91)
            for x,y,z in [(.06,.08,1),(.48,.46,1.1),(.93,.88,1.24)]:
                window=(55,151,970,884)
                out=framing(size,safe,window,(x,y,z))
                ix,iy=out['position']
                w,h=[v*out['scale']/100 for v in size]
                l,t,r,b=[out[k]/100 for k in ('left','top','right','bottom')]
                self.assertGreaterEqual(l,.06-1e-8)
                self.assertGreaterEqual(t,.08-1e-8)
                self.assertGreaterEqual(r,.06-1e-8)
                self.assertGreaterEqual(b,.09-1e-8)
                self.assertAlmostEqual(ix+w*(l-.5),55)
                self.assertAlmostEqual(iy+h*(t-.5),151)
                self.assertAlmostEqual(w*(1-l-r),970)
                self.assertAlmostEqual(h*(1-t-b),884)

    def test_rejects_revealing_border_or_covering_brand_and_captions(self):
        for window,focus in [((0,10,930,890),(.5,.5,1)),((10,150,1080,800),(.5,.5,1)),
                             ((60,240,960,1200),(.5,.5,1)),((60,180,960,910),(.01,.5,1)),
                             ((60,180,960,910),(.5,.5,.5))]:
            with self.assertRaises(ValueError):
                framing((2048,1870),(.05,.06,.94,.9),window,focus)

    def test_nonzero_information_in_the_crop(self):
        out=framing((1920,1080),(0,0,1,1),(60,150,960,540),(.5,.5,1))
        self.assertAlmostEqual(out['scale'],50)
        self.assertEqual(out['position'],(540,420))
