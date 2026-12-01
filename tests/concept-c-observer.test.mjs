import assert from 'node:assert/strict';
import {defineObserverPerformance,observerAt,observerFaceAt,observerFaces} from '../src/framework/characters/concept-c-observer.ts';

const cue=(at,gaze,expression='neutral',headTilt=0)=>({at,gaze,expression,headTilt});
const performance=defineObserverPerformance({cues:[cue(0,[0,0]),cue(1,[0,0]),
  cue(2,[-8,-5],'skeptical',-3),cue(3,[-8,-5],'skeptical',-3),
  cue(4,[8,5],'concerned',2),cue(5,[8,5],'concerned',2),
  cue(6,[0,0],'understood')],blinks:[2.5]});
assert.throws(()=>defineObserverPerformance({cues:[],blinks:[]}));
for(const bad of [cue(0,[9,0]),cue(0,[0,6]),cue(0,[0,0],'wrong'),cue(0,[0,0],'neutral',8),cue(NaN,[0,0])]) {
  assert.throws(()=>defineObserverPerformance({cues:[bad],blinks:[]}));
}
assert.throws(()=>defineObserverPerformance({cues:[cue(1,[0,0]),cue(1,[0,0])],blinks:[]}));
assert.throws(()=>defineObserverPerformance({cues:[cue(0,[0,0])],blinks:[Infinity]}));
assert.throws(()=>observerAt(NaN,performance));
assert.equal(observerAt(-5,performance).gazeX,0);
assert.equal(observerAt(60,performance).expression,'understood');
assert.equal(observerAt(2.5,performance).blink,1);
assert.equal(observerAt(2.1,performance).blink,0);
// Eye attention lands before facial recognition: independently timed tracks.
assert.equal(observerAt(1.6,performance).gazeX,-8);
assert.ok(observerAt(1.6,performance).expressionMix<0.5);
// Out-of-order seeking and differing fps produce identical source-time states.
const seekTimes=[5.7,1.3,3.8,0,6,2.5];
for(const seconds of seekTimes) {
  const state=observerAt(seconds,performance);
  assert.deepEqual(state,observerAt(seconds,performance));
  assert.deepEqual(state,observerAt(seconds*60/60,performance));
}
const faceAt=t=>{const s=observerAt(t,performance);return observerFaceAt(s.expressionFrom,s.expression,s.expressionMix);};
// No face-path discontinuity at any authored boundary, even backwards seeks.
for(const c of performance.cues.slice(1)) {
  const before=faceAt(c.at-1e-6),after=faceAt(c.at+1e-6);
  for(const key of Object.keys(before)) assert.ok(Math.abs(before[key]-after[key])<0.001);
}
for(const fps of [24,30,60]) for(let f=0;f<=7*fps;f++) {
  const state=observerAt(f/fps,performance),face=faceAt(f/fps);
  assert.ok(Math.abs(state.gazeX)<=8&&Math.abs(state.gazeY)<=5&&Math.abs(state.headTilt)<=5);
  assert.ok(state.blink>=0&&state.blink<=1);
  assert.ok(Object.values(face).every(Number.isFinite));
  assert.ok(face.eyeHeight>=16&&face.eyeHeight<=21);
}
assert.equal(new Set(Object.values(observerFaces).map(f=>JSON.stringify(f))).size,4);
console.log('PASS: independent observer timing, deterministic seeks, boundary continuity, invalid cues and facial bounds');
