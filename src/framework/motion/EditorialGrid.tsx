import React from 'react';
import {Img,staticFile,interpolateColors} from 'remotion';
export type EditorialGridTone='red'|'teal'|'electric-blue'|'violet'|'amber'|'ice-white';
const lightBackground:Record<EditorialGridTone,string>={
 red:'#FFF1EF',teal:'#EAF5EF','electric-blue':'#EDF3FF',
 violet:'#F3EDF9',amber:'#FFF4E7','ice-white':'#F8FAFC',
};
/** Supplied grid is a separate rear plane; travel is shot-owned, deterministic 0..1. */
export const EditorialGrid:React.FC<{tone:EditorialGridTone;travel:number;dark?:boolean;nextTone?:EditorialGridTone;nextDark?:boolean;mix?:number;textureOpacity?:number;bottomFade?:boolean}>=({tone,travel,dark=false,nextTone,nextDark=false,mix=0,textureOpacity,bottomFade=true})=>{
 const p=Math.max(0,Math.min(1,travel));
 const blend=nextTone?Math.max(0,Math.min(1,mix)):0;
 const base=dark?'#231C19':lightBackground[tone];
 const background=nextTone?(dark&&!nextDark
  ?interpolateColors(blend,[0,.5,1],[base,'#A68C70',lightBackground[nextTone]])
  :interpolateColors(blend,[0,1],[base,nextDark?'#231C19':lightBackground[nextTone]])):base;
 const opacity=textureOpacity??(dark?.58:.45);
 const gridStyle:React.CSSProperties={position:'absolute',left:-70,top:-100,width:1220,height:2169,
  transformOrigin:'50% 58%',transform:`translate(${-36*p}px, ${28*p}px) perspective(1800px) rotateY(${-5+7*p}deg) scale(${1+.035*p})`};
 return <div style={{position:'absolute',inset:0,overflow:'hidden',pointerEvents:'none',
  background}}>
  <Img src={staticFile(`ourbites-grids/${tone}.png`)} style={{...gridStyle,opacity:opacity*(1-blend)}}/>
  {nextTone&&<Img src={staticFile(`ourbites-grids/${nextTone}.png`)} style={{...gridStyle,opacity:opacity*blend}}/>}
  {bottomFade&&<div style={{position:'absolute',inset:0,background:dark?
   'linear-gradient(transparent 60%,#231C1970 100%)':'linear-gradient(transparent 57%,#FBFAF5C0 83%)'}}/>}
 </div>;
};
