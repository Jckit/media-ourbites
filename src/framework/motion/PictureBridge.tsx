import React from 'react';
import {AbsoluteFill,useVideoConfig} from 'remotion';
import {move} from './EditorialStage';

type Bridge = {to:string; before:number; after:number; mode:string; anchor?:number[]; reason:string};
type Window = Bridge & {cut:number; start:number; end:number};

// Absolute source frames stop at the edge of each handle. Caption and speech
// clocks stay live in the parent, including when a picture arrives early.
export function planBridges(cuts:Record<string,number>, plan:Bridge[], duration:number):Window[]{
  const starts=Object.values(cuts).sort((a,b)=>a-b);
  let last=0;
  return plan.map(item=>{
    const {to,before,after,mode,anchor}=item;
    const cut=cuts[to], index=starts.indexOf(cut);
    const start=cut-before, end=cut+after;
    if(index<1 || ![before,after,cut].every(Number.isInteger) || before<0 || after<0 ||
        start>=end || start<last || start<starts[index-1] || end>(starts[index+1]??duration) ||
        !['dial','paper','mix','shade'].includes(mode) || !item.reason.trim())
      throw Error('Invalid picture overlap into '+to);
    if(mode==='dial' && (anchor?.length!==2 || !anchor.every(n=>Number.isFinite(n)&&n>=0&&n<=1)))
      throw Error('Dial needs a normalized anchor');
    last=end;
    return {...item,cut,start,end};
  });
}

export function PictureBridge({frame,windows,picture,edge,background}:{
  frame:number;windows:Window[];picture:(sourceFrame:number)=>React.ReactNode;edge:string;background:string;
}){
  const {width,height}=useVideoConfig();
  const active=windows.find(w=>w.start<=frame&&frame<w.end);
  if(!active)return <>{picture(frame)}</>;
  const {start,end,cut,mode,anchor}=active;
  // When there is no pre-roll the first frame already belongs to the new
  // shot. Showing it here would flash the new image before the overlap.
  if(frame===start)return <>{picture(Math.min(frame,cut-1))}</>;
  const p=mode==='dial'?move(frame,start,end,x=>x*x*(3-2*x)):move(frame,start,end);
  const x=(anchor?.[0]??.5)*width, y=(anchor?.[1]??.5)*height;
  const radius=p*Math.hypot(Math.max(x,width-x),Math.max(y,height-y));
  // A soft travelling paper edge avoids exposing two sets of figures.
  const feather=mode==='shade'?28:7;
  const h=(100+2*feather)*p-feather;
  const mask=mode==='paper'||mode==='shade'
    ?'linear-gradient(174deg,#000 '+(h-feather)+'%,transparent '+(h+feather)+'%)':undefined;
  return <>
    {picture(Math.min(frame,cut-1))}
    {mode==='shade'&&<AbsoluteFill style={{background,opacity:.83*Math.sin(Math.PI*p)}}/>}
    <AbsoluteFill style={{background,opacity:mode==='mix'?p:1,
      clipPath:mode==='dial'?'circle('+radius+'px at '+x+'px '+y+'px)':undefined,
      maskImage:mask,WebkitMaskImage:mask}}>
      {picture(Math.max(frame,cut))}
    </AbsoluteFill>
    {mode==='dial'&&<svg width={width} height={height} style={{position:'absolute'}}>
      {[0,15].map(offset=><circle key={offset} cx={x} cy={y} r={radius+offset}
        fill="none" stroke={edge} opacity={Math.sin(p*Math.PI)*(1-move(p,.4,.72))} strokeWidth={offset?2:6}/>)}
    </svg>}
  </>;
}
