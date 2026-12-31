import React from 'react';
import {staticFile} from 'remotion';
import {PhotoMatte, spokenLayers} from './SpokenLayers';
import {Insert, insertTrack} from './InsertTrack';

// The director selects an original. Its crop and silhouette share native source
// coordinates. Placement uses canvas pixels. One width controls both axes.
export type CutoutArt = {
  sourceKind: string;
  source: string;
  file: string;
  sha256: string;
  direction: string;
  native: readonly number[];
  crop: readonly number[];
  maxWidth: number;
  grade: readonly number[];
  path: string;
  rim: number;
};

type Layers = ReturnType<typeof spokenLayers>;
type Landmark = Parameters<Layers['frame']>[0];
type Pose = readonly [
  at: Landmark, left: number, top: number, width: number,
  angle?: number, easeOut?: (t: number) => number
];

export function directCutout(art: CutoutArt, timeline: Layers, poses: readonly Pose[]) {
  const [w, h] = art.native;
  const [x, y, cw, ch] = art.crop;
  const [light, contrast, saturation] = art.grade;
  if (art.sourceKind !== 'original' || !art.direction.trim() || !art.source.trim() ||
      !/^[0-9a-f]{64}$/.test(art.sha256) || !art.path.trim()) {
    throw Error('Expected directed, identified original artwork');
  }
  if (art.native.length !== 2 || art.crop.length !== 4 ||
      ![w, h, x, y, cw, ch].every(Number.isInteger) ||
      x < 0 || y < 0 || cw <= 0 || ch <= 0 || x + cw > w || y + ch > h ||
      !Number.isFinite(art.maxWidth) || art.maxWidth <= 0 || art.maxWidth > cw) {
    throw Error('Invalid native crop or insufficient source pixels for ' + art.file);
  }
  if (art.grade.length !== 3 || ![light, contrast, saturation, art.rim].every(
    n => Number.isFinite(n) && n >= 0
  )) throw Error('Invalid cutout treatment');
  const track = timeline.layer(poses.map(([at, left, top, width, angle, ease]) => {
    if (width > art.maxWidth) throw Error('Pose exceeds directed size for ' + art.file);
    return [at, left, top, width, width * ch / cw, 1, angle, ease] as const;
  }));
  return {art, track};
}

type Plan = {art: CutoutArt; track: ReturnType<typeof insertTrack>};

export function DirectedCutout({plan, frame}: {plan: Plan; frame: number}) {
  const {art, track} = plan;
  const pose = track(frame);
  if (!pose) return null;
  if (!(pose.width > 0 && pose.width <= art.maxWidth)) {
    throw Error('Motion overshot the approved crop scale for ' + art.file);
  }
  const [w, h] = art.native;
  const [x, y, cw] = art.crop;
  const scale = pose.width / cw;
  const [light, contrast, saturation] = art.grade;
  return <Insert frame={frame} track={track} matte="cutout">
    <div style={{
      position: 'absolute', left: -x * scale, top: -y * scale,
      width: w * scale, height: h * scale, overflow: 'visible',
    }}>
      <PhotoMatte src={staticFile(art.file)} size={[w, h]} path={art.path}
        rim={art.rim / scale}
        imageFilter={'brightness(' + light + ') contrast(' + contrast + ') saturate(' + saturation + ')'}/>
    </div>
  </Insert>;
}
