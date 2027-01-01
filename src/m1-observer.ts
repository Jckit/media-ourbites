import type {HostPose} from './OurbitesHost';
import {defineObserverPerformance, type ObserverExpression} from './framework/characters/concept-c-observer';

export const m1ObserverLayout = {
  width:560, height:560*520/360, left:500,
  faceStrokeScale:.62, cropY:390,
  top:1920-390*560/360, captionTop:1130,
} as const;

/** M1's own current scene clock, never the historical H1 proof's performance. */
export const m1ObserverPerformance = (boundaries: readonly number[]) => {
  if (boundaries.length!==7 || boundaries[0]!==0 || boundaries.some((v,i)=>
    !Number.isFinite(v) || (i>0 && v<=boundaries[i-1]))) throw new Error('Invalid M1 observer clock');
  const endFaces:ObserverExpression[]=['skeptical','neutral','concerned','understood','concerned','skeptical'];
  const cues = boundaries.slice(0,6).flatMap((start,i)=>{
    const span=boundaries[i+1]-start;
    const from:ObserverExpression=i===0?'concerned':endFaces[i-1];
    if(i===3) return [
      {at:start,gaze:[-6,-4] as const,expression:from,headTilt:-1},
      {at:start+span*.30,gaze:[-6,-3] as const,expression:from,headTilt:-2},
      {at:start+span*.44,gaze:[-3,-5] as const,expression:'neutral' as const,headTilt:-2},
      {at:start+span*.66,gaze:[-3,-5] as const,expression:'understood' as const,headTilt:1},
      {at:start+span*.86,gaze:[-7,-1] as const,expression:'understood' as const,headTilt:1},
    ];
    return [
      {at:start,gaze:[-5,-4] as const,expression:from,headTilt:-1},
      {at:start+span*.28,gaze:[-6,-4] as const,expression:from,headTilt:-2},
      {at:start+span*.72,gaze:(i===0||i===5?[0,0]:[-5,-3]) as readonly [number,number],expression:endFaces[i],headTilt:i===2?-2:1},
      {at:start+span*.94,gaze:(i===0||i===5?[0,0]:[-5,-3]) as readonly [number,number],expression:endFaces[i],headTilt:i===5?0:1},
    ];
  });
  return defineObserverPerformance({cues,blinks:boundaries.slice(0,6).map((start,i)=>
    start+(boundaries[i+1]-start)*(i===3?.92:.83))});
};

/** Thought-led arm changes, separate from gaze/expression and never driving a graphic. */
export const m1BodyAt=(seconds:number,boundaries:readonly number[])=>{
  m1ObserverPerformance(boundaries);
  const plans:readonly (readonly [number,HostPose])[][]=[
    [[0,'neutral'],[.12,'react'],[.46,'think'],[.83,'neutral']],
    [[0,'neutral'],[.18,'explain'],[.7,'neutral']],
    [[0,'neutral'],[.28,'react'],[.65,'think']],
    [[0,'think'],[.22,'neutral'],[.57,'explain'],[.87,'neutral']],
    [[0,'neutral'],[.08,'react'],[.42,'explain'],[.82,'think']],
    [[0,'think'],[.46,'explain'],[.78,'neutral']],
  ];
  const cues=plans.flatMap((rows,i)=>rows.map(([p,pose])=>({at:boundaries[i]+p*(boundaries[i+1]-boundaries[i]),pose})));
  let i=0;while(i<cues.length-1&&cues[i+1].at<=seconds)i++;
  const u=Math.max(0,Math.min(1,(seconds-cues[i].at)/.48));
  return {pose:cues[i].pose,poseFrom:cues[Math.max(0,i-1)].pose,poseMix:1-Math.pow(1-u,3)};
};
