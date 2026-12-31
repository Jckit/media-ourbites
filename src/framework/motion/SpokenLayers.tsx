import React from 'react';
import {Img} from 'remotion';
import type {WordCaptionCue} from '../captions/word-captions';
import {insertTrack,type InsertKey} from './InsertTrack';

type Anchor=readonly [lineId:string,token:string,offsetFrames?:number];
type Ease=(progress:number)=>number;
type Key=readonly [at:Anchor,x:number,y:number,width:number,height:number,opacity?:number,angle?:number,easeOut?:Ease];

// Resolve once per cut. A changed read must fail loudly if a landmark disappears.
export function spokenLayers(words:readonly WordCaptionCue[],fps:number) {
  if(!Number.isFinite(fps)||fps<=0)throw Error('Invalid timeline fps');
  function frame([line,token,offset=0]:Anchor){
    const hits=words.filter(w=>w.lineId===line && w.text===token);
    if(hits.length!==1||!Number.isInteger(offset))throw Error('Ambiguous or missing landmark '+line+' '+token);
    const start=Math.ceil(hits[0].startSourceSeconds*fps-1e-8)+offset;
    if(!Number.isInteger(start)||start<0)throw Error('Invalid landmark frame');
    return start;
  }
  function layer(keys:readonly Key[]){
    const curves=new Map<number,Ease>();
    const stops=keys.map(([at,x,y,w,h,opacity,angle,ease]):InsertKey=>{
      const f=frame(at);
      if(ease)curves.set(f,ease);
      return [f,x,y,w,h,opacity,angle];
    });
    return insertTrack(stops,curves);
  }
  return {frame,layer};
}

// Paths use a measured preview of the entire source. Keep original pixels, including hair and product edges.
export function PhotoMatte({src,size,path,rim=0,imageFilter}:{
  src:string;size:readonly [number,number];path:string;rim?:number;imageFilter?:string;
}){
  const [w,h]=size;
  if(!(w>0&&h>0&&rim>=0)||!path.trim())throw Error('Invalid photograph matte');
  const id='matte'+React.useId().replace(/[^a-zA-Z0-9_-]/g,'');
  return <svg viewBox={'0 0 '+w+' '+h} style={{width:'100%',height:'100%',overflow:'visible',display:'block',
    filter:'drop-shadow(0 12px 12px #08080b66)'}}>
    <defs><clipPath id={id}><path d={path}/></clipPath></defs>
    {rim>0&&<path d={path} fill="none" stroke="#fff6e3" strokeWidth={2*rim} strokeLinejoin="round"/>}
    <foreignObject width={w} height={h} clipPath={'url(#'+id+')'}>
      <Img src={src} style={{width:'100%',height:'100%',display:'block',filter:imageFilter}}/>
    </foreignObject>
  </svg>;
}
