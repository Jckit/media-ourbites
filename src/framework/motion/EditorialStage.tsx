import React from 'react';
import {AbsoluteFill,Easing,Img,interpolate,staticFile} from 'remotion';

const settle=Easing.bezier(.58,.04,.22,1);
export function move(time:number,start:number,end:number,ease=settle){
  if(![time,start,end].every(Number.isFinite)||end<=start)throw new Error('Invalid editorial move interval');
  return interpolate(time,[start,end],[0,1],{easing:ease,extrapolateLeft:'clamp',extrapolateRight:'clamp'});
}

export type Point=readonly [number,number];
// Keep one point of the original artwork under the lens, even during a scale change.
export function focusTransform(anchor:Point,scale:number,destination:Point=anchor,angle=0){
  if(![...anchor,...destination,scale,angle].every(Number.isFinite)||scale<=0)
    throw new Error('Camera coordinates must be finite and scale must be positive');
  const rotation=angle?` rotate(${angle})`:'';
  return `translate(${destination[0]} ${destination[1]})${rotation} scale(${scale}) translate(${-anchor[0]} ${-anchor[1]})`;
}

export const CameraPlane=({children,anchor,scale,to,angle,opacity}:React.PropsWithChildren<{
  anchor:Point;scale:number;to?:Point;angle?:number;opacity?:number;
}>)=><g opacity={opacity} transform={focusTransform(anchor,scale,to,angle)}>{children}</g>;

// Screen space, above the environment and below evidence, titles and captions.
// The original 1080 x 1920 bleed is large enough for a full shot cycle.
export const StageTexture=({time,opacity=.28}:{time:number;opacity?:number})=>{
  const travel=Math.min(44,Math.max(0,time));
  return <Img src={staticFile('ourbites-grids/ice-white.png')} style={{position:'absolute',left:-64,top:-120,
    width:1220,height:2169,opacity,transform:`translate(${-1.6*travel}px,${1.45*travel}px)`}}/>;
};

// A short exposure dip bridges changes in lighting. Do not dissolve competing figures.
export const CutShadow=({time,cuts,depth=.31,radius=.37,color='#112C43'}:{
  time:number;cuts:readonly number[];depth?:number;radius?:number;color?:string;
})=>{
  const distance=Math.min(...cuts.map(cut=>Math.abs(time-cut)));
  return distance<radius?<AbsoluteFill style={{background:color,opacity:depth*(1-move(distance,0,radius))}}/>:null;
};

// Continuous pose across two shots. Interpolate position and scale independently from the camera.
export type PaperPose={x:number;y:number;scale:number;angle:number};
export function carry(from:PaperPose,to:PaperPose,progress:number):PaperPose{
  const p=Math.min(1,Math.max(0,progress));
  const mix=(a:number,b:number)=>a+(b-a)*p;
  return {x:mix(from.x,to.x),y:mix(from.y,to.y),scale:mix(from.scale,to.scale),angle:mix(from.angle,to.angle)};
}
