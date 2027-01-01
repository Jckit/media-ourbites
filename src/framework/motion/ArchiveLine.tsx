import React from 'react';
import {Img} from 'remotion';

// Crop in source pixels before the excerpt becomes visible. Sibling lines can
// contain later amounts. Never scale the type independently of the scan.
export function ArchiveLine({src,sourceWidth,region,width,highlight,progress}:{
  src:string;sourceWidth:number;region:readonly [number,number,number,number];width:number;
  highlight:readonly [number,number];progress:number;
}){
  const [x,y,w,h]=region;
  const [left,right]=highlight;
  if(![x,y,w,h,width,sourceWidth,left,right,progress].every(Number.isFinite)||
    x<0||y<0||Math.min(w,h,width)<=0||x+w>sourceWidth||left<0||right>1||left>=right)
    throw new Error('Invalid source crop or highlight');
  // The shot controls visibility. A zero value holds an unmarked excerpt.
  const zoom=width/w;
  return <div style={{position:'absolute',left:'50%',top:'50%',transform:'translate(-50%, -50%)',
    width,height:h*zoom,overflow:'hidden'}}>
    <Img src={src} style={{position:'absolute',width:sourceWidth*zoom,
      left:-x*zoom,top:-y*zoom,mixBlendMode:'multiply'}}/>
    <div style={{position:'absolute',inset:0,left:width*left,width:width*(right-left)*Math.max(0,Math.min(1,progress)),
      background:'#FFCF4F8C',mixBlendMode:'multiply'}}/>
  </div>;
}
