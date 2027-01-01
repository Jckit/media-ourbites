import React from 'react';
import {move} from './EditorialStage';
import {EditorialMediaFrame} from './EditorialMediaFrame';

export type InsertKey = readonly [frame:number,x:number,y:number,width:number,height:number,opacity?:number,angle?:number];
type Ease=(progress:number)=>number;
type Pose = {x:number;y:number;width:number;height:number;opacity:number;angle:number};

// Interpolate the insert's aperture in canvas space. Its contents keep their
// native proportions. No adjustment of the underlying scene or word clock.
export function insertTrack(keys:readonly InsertKey[],easeFrom:ReadonlyMap<number,Ease>=new Map()){
  if(keys.length<2)throw Error('An insert needs an in and an out frame');
  const stops=keys.map(([frame,x,y,width,height,opacity=1,angle=0],i)=>{
    if(!Number.isInteger(frame)||frame<0||(i>0&&keys[i-1][0]>=frame)||
      ![x,y,width,height,opacity,angle].every(Number.isFinite)||width<=0||height<=0||opacity<0||opacity>1)
      throw Error('Invalid insert keyframe '+i);
    return {frame,x,y,width,height,opacity,angle};
  });
  return (frame:number):Pose|null=>{
    if(frame<stops[0].frame||frame>=stops[stops.length-1].frame)return null;
    const i=stops.findIndex(s=>s.frame>frame);
    const a=stops[i-1],b=stops[i],p=move(frame,a.frame,b.frame,easeFrom.get(a.frame));
    const blend=(key:keyof Pose)=>a[key]+(b[key]-a[key])*p;
    return {x:blend('x'),y:blend('y'),width:blend('width'),height:blend('height'),
      angle:blend('angle'),opacity:blend('opacity')};
  };
}

export function Insert({track,frame,matte='frame',children}:React.PropsWithChildren<{
  track:ReturnType<typeof insertTrack>;frame:number;matte?:'frame'|'cutout'
}>){
  const pose=track(frame);
  if(!pose||pose.opacity===0)return null;
  const {x,y,width,height,angle,opacity}=pose;
  const style:React.CSSProperties={position:'absolute',left:x,top:y,width,height,opacity,
    transform:'rotate('+angle+'deg)'};
  return matte==='cutout'?<div style={style}>{children}</div>:
    <EditorialMediaFrame style={{...style,padding:3,background:'#ccbc9488',boxShadow:'0 18px 34px #0005'}}>
      {children}
    </EditorialMediaFrame>;
}
