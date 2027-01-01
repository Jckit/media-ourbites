import React from 'react';

export type SetPlanes={
  far:React.ReactNode; middle:React.ReactNode; near:React.ReactNode; travel?:number;
};

// Blend opaque scenery across the edit. The evidence switches once at the
// measured frame, with a shorter fall and rise so labels never double up.
export function environmentHandoff(frame:number,cut:number,lead:number,tail:number){
  if(![frame,cut,lead,tail].every(Number.isInteger)||lead<1||tail<1)
    throw new Error('Expected whole frames and positive transition durations');
  const ease=(v:number)=>{
    const u=Math.max(0,Math.min(1,v));
    return u*u*(3-2*u);
  };
  const distance=frame-cut+.5;
  const duration=distance<0?lead:tail;
  const blend=ease(.5+.5*distance/duration);
  const evidence=ease(Math.abs(distance)/Math.ceil(duration*.63));
  return {blend,evidence};
}

function Planes({far,middle,near,travel=0}:SetPlanes){
  if(!Number.isFinite(travel)) throw new Error('Invalid environment travel');
  return <>
    <g data-plane="distance" transform={`translate(${travel*.15} 0)`}>{far}</g>
    <g data-plane="architecture" transform={`translate(${travel*.55} 0)`}>{middle}</g>
    <g data-plane="foreground" transform={`translate(${travel} 0)`}>{near}</g>
  </>;
}

// Both sets share one namespace for paint servers. Only the set receives parallax.
export function EnvironmentStage({place,defs,incoming,...planes}:SetPlanes & {
  place:string; defs:React.ReactNode; incoming?:{planes:SetPlanes;opacity:number};
}){
  if(!place.trim()) throw new Error('Invalid environment direction');
  return <svg viewBox="0 0 1080 1920" data-environment={place} aria-hidden="true"
    style={{position:'absolute',inset:0,width:'100%',height:'100%',pointerEvents:'none'}}>
    <defs>{defs}</defs>
    <Planes {...planes}/>
    {incoming&&<g data-incoming="" opacity={incoming.opacity}><Planes {...incoming.planes}/></g>}
  </svg>;
}
