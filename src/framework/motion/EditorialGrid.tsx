import React from 'react';
import {AbsoluteFill,Img,staticFile,interpolateColors} from 'remotion';
import {move} from './EditorialStage';

// Global time, even during overlapping shots. Multiple frequencies avoid
// a visible loop and avoid random jitter during out-of-order frame renders.
export function gridOffset(seconds:number,amplitude=12){
  if(!Number.isFinite(seconds)||!Number.isFinite(amplitude)||amplitude<0)throw Error('Invalid grid motion');
  return [
    amplitude*(.68*Math.sin(1.09*seconds)+.32*Math.sin(2.51*seconds)),
    amplitude*(.72*Math.cos(.92*seconds)+.28*Math.sin(2.13*seconds))
  ];
}

export function DriftingGrid({seconds,spacing=96,amplitude=12,strength=.44}:{
  seconds:number;spacing?:number;amplitude?:number;strength?:number;
}){
  const [x,y]=gridOffset(seconds,amplitude);
  const line='#497876';
  return <AbsoluteFill style={{pointerEvents:'none',opacity:strength,mixBlendMode:'lighten',
    maskImage:'linear-gradient(#0003,transparent 11%,transparent 42%,#000 58%,#000 80%,#0009)',
    backgroundImage:'linear-gradient('+line+' 2px,transparent 2px),linear-gradient(90deg,'+line+' 2px,transparent 2px)',
    backgroundPosition:x+'px '+y+'px',backgroundSize:spacing+'px '+spacing+'px'}}/>;
}

// Secondary assets can enter on a word. Keep the hero, labels and captions fixed.
export function AssetCue({seconds,on,off,duration=.24,travel=48,children}:React.PropsWithChildren<{
  seconds:number;on:number;off?:number;duration?:number;travel?:number;
}>){
  if(duration<=0||off!==undefined&&off<=on)throw Error('Check asset cue interval');
  if(seconds<on||off!==undefined&&seconds>=off)return null;
  const entry=move(seconds,on,on+duration);
  const exit=off===undefined?0:move(seconds,off-duration,off);
  return <AbsoluteFill style={{opacity:(.15+.85*entry)*(1-exit),
    transform:'translateY('+travel*(1-entry-exit)+'px)'}}>{children}</AbsoluteFill>;
}

export type EditorialGridTone='red'|'teal'|'electric-blue'|'violet'|'amber'|'ice-white';
const lightBackground:Record<EditorialGridTone,string>={
 red:'#FFF1EF',teal:'#EAF5EF','electric-blue':'#EDF3FF',
 violet:'#F3EDF9',amber:'#FFF4E7','ice-white':'#F8FAFC',
};
/** Supplied grid is a separate rear plane; travel is shot-owned, deterministic 0..1. */
export const EditorialGrid:React.FC<{tone:EditorialGridTone;travel:number;dark?:boolean;nextTone?:EditorialGridTone;nextDark?:boolean;mix?:number;textureOpacity?:number;bottomFade?:boolean;seconds?:number}>=({tone,travel,dark=false,nextTone,nextDark=false,mix=0,textureOpacity,bottomFade=true,seconds})=>{
 const [dx,dy]=seconds===undefined?[0,0]:gridOffset(seconds);
 const p=Math.max(0,Math.min(1,travel));
 const blend=nextTone?Math.max(0,Math.min(1,mix)):0;
 const base=dark?'#231C19':lightBackground[tone];
 const background=nextTone?(dark&&!nextDark
  ?interpolateColors(blend,[0,.5,1],[base,'#A68C70',lightBackground[nextTone]])
  :interpolateColors(blend,[0,1],[base,nextDark?'#231C19':lightBackground[nextTone]])):base;
 const opacity=textureOpacity??(dark?.58:.45);
 const gridStyle:React.CSSProperties={position:'absolute',left:-70,top:-100,width:1220,height:2169,
  transformOrigin:'50% 58%',transform:`translate(${-36*p+dx}px, ${28*p+dy}px) perspective(1800px) rotateY(${-5+7*p}deg) scale(${1+.035*p})`};
 return <div style={{position:'absolute',inset:0,overflow:'hidden',pointerEvents:'none',
  background}}>
  <Img src={staticFile(`ourbites-grids/${tone}.png`)} style={{...gridStyle,opacity:opacity*(1-blend)}}/>
  {nextTone&&<Img src={staticFile(`ourbites-grids/${nextTone}.png`)} style={{...gridStyle,opacity:opacity*blend}}/>}
  {bottomFade&&<div style={{position:'absolute',inset:0,background:dark?
   'linear-gradient(transparent 60%,#231C1970 100%)':'linear-gradient(transparent 57%,#FBFAF5C0 83%)'}}/>}
 </div>;
};
