/** Authored observer acting, in seconds. No idle loops, prop control or randomness. */
export type ObserverExpression = 'neutral' | 'skeptical' | 'concerned' | 'understood';
export type ObserverCue = Readonly<{
  at: number;
  gaze: readonly [number, number];
  expression: ObserverExpression;
  headTilt: number;
}>;
export type ObserverPerformance = Readonly<{
  cues: readonly ObserverCue[];
  blinks: readonly number[];
}>;

export const observerFaces = {
  neutral:    {leftBrow:111, rightBrow:110, mouthStart:202, mouthControl:206, mouthEnd:202, eyeHeight:19},
  skeptical:  {leftBrow:98, rightBrow:124, mouthStart:205, mouthControl:198, mouthEnd:202, eyeHeight:16},
  concerned:  {leftBrow:101, rightBrow:101, mouthStart:211, mouthControl:190, mouthEnd:211, eyeHeight:21},
  understood: {leftBrow:113, rightBrow:109, mouthStart:200, mouthControl:219, mouthEnd:198, eyeHeight:18},
} as const;
const clamp = (n: number, min: number, max: number) => Math.max(min, Math.min(max, n));
const mix = (a: number, b: number, p: number) => a + (b-a)*p;
const smooth = (p: number) => p*p*(3-2*p);

/** Fail early at authoring time; cue order is deliberate, never silently sorted. */
export const defineObserverPerformance = (performance: ObserverPerformance): ObserverPerformance => {
  if (!performance.cues.length) throw new Error('Observer needs at least one cue');
  performance.cues.forEach((cue, i) => {
    if (![cue.at, ...cue.gaze, cue.headTilt].every(Number.isFinite) || cue.at < 0 ||
        (i > 0 && cue.at <= performance.cues[i-1].at) ||
        !Object.hasOwn(observerFaces, cue.expression) || Math.abs(cue.gaze[0]) > 8 ||
        Math.abs(cue.gaze[1]) > 5 || Math.abs(cue.headTilt) > 5) {
      throw new Error('Invalid observer cue: use ordered seconds, gaze ±8/±5 and tilt ±5');
    }
  });
  if (performance.blinks.some(t => !Number.isFinite(t) || t < 0)) throw new Error('Invalid blink time');
  return performance;
};

/** Cue is the settled endpoint. Hold by repeating a state at the next time.
 * Eyes arrive first, then head, then facial response; the body stays planted. */
export const observerAt = (seconds: number, performance: ObserverPerformance) => {
  if (!Number.isFinite(seconds)) throw new Error('Observer time must be finite');
  const cues = performance.cues;
  if (!cues.length) throw new Error('Observer needs cues');
  const next = cues.findIndex(cue => cue.at > seconds);
  const a = cues[next === 0 ? 0 : next === -1 ? cues.length-1 : next-1];
  const b = next <= 0 ? a : cues[next];
  const p = b.at === a.at ? 1 : clamp((seconds-a.at)/(b.at-a.at), 0, 1);
  const eye = smooth(clamp(p/0.55, 0, 1));
  const head = smooth(clamp((p-0.16)/0.70, 0, 1));
  const face = smooth(clamp((p-0.30)/0.70, 0, 1));
  return {
    gazeX: mix(a.gaze[0], b.gaze[0], eye), gazeY: mix(a.gaze[1], b.gaze[1], eye),
    headTilt: mix(a.headTilt, b.headTilt, head),
    expressionFrom: a.expression, expression: b.expression, expressionMix: face,
    blink: performance.blinks.reduce((value, center) => Math.max(value,
      smooth(clamp(1-Math.abs(seconds-center)/0.11, 0, 1))), 0),
  };
};

/** One path/eye pair morphs; never crossfade duplicate faces or hands. */
export const observerFaceAt = (from: ObserverExpression, to: ObserverExpression, amount: number) => {
  const a=observerFaces[from], b=observerFaces[to], p=clamp(amount,0,1);
  return {
    leftBrow:mix(a.leftBrow,b.leftBrow,p), rightBrow:mix(a.rightBrow,b.rightBrow,p),
    mouthStart:mix(a.mouthStart,b.mouthStart,p), mouthControl:mix(a.mouthControl,b.mouthControl,p),
    mouthEnd:mix(a.mouthEnd,b.mouthEnd,p), eyeHeight:mix(a.eyeHeight,b.eyeHeight,p),
  };
};
