import React from 'react';
import {AbsoluteFill,interpolate,useCurrentFrame,useVideoConfig} from 'remotion';
import {OurbitesHostConceptC} from '../characters/OurbitesHostConceptC';
import {defineObserverPerformance,observerAt,type ObserverExpression} from '../characters/concept-c-observer';
import {PaperHingeReveal} from '../motion/PaperHingeReveal';

/** Different layout, target direction, pacing and stakes. Entirely fictional. */
export const receiptObserverPerformance=defineObserverPerformance({
  cues:[
    {at:0,gaze:[0,0],expression:'neutral',headTilt:0},
    {at:0.6,gaze:[-8,-4],expression:'neutral',headTilt:-1},
    {at:1.55,gaze:[-8,-4],expression:'neutral',headTilt:-1},
    {at:2.35,gaze:[-7,1],expression:'skeptical',headTilt:-3},
    {at:3.3,gaze:[-7,1],expression:'skeptical',headTilt:-3},
    {at:4.25,gaze:[-8,3],expression:'concerned',headTilt:1},
    {at:4.65,gaze:[-8,3],expression:'concerned',headTilt:1},
    {at:5.5,gaze:[-6,1],expression:'understood',headTilt:2},
    {at:6.25,gaze:[-6,1],expression:'understood',headTilt:2},
    {at:7.1,gaze:[0,0],expression:'understood',headTilt:0},
  ],blinks:[1.8,4.7,6.65],
});

export const HostConceptCObserverProof:React.FC=()=>{
  const frame=useCurrentFrame(),{fps}=useVideoConfig(),seconds=frame/fps;
  const ink='#142B38',teal='#087E83',red='#D8503D';
  const fee=interpolate(seconds,[1.65,2.1],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp'});
  return <AbsoluteFill style={{background:'#F5EFE1',color:ink,fontFamily:'Arial, sans-serif',
    backgroundImage:'linear-gradient(#142b3808 1px, transparent 1px),linear-gradient(90deg,#142b3808 1px,transparent 1px)',
    backgroundSize:'100px 100px'}}>
    <div style={{position:'absolute',left:76,top:82,fontSize:30,fontWeight:800}}>OURBITES / CHARACTER DRAFT</div>
    <div style={{position:'absolute',left:76,top:238,fontSize:90,fontWeight:900,lineHeight:1.05,letterSpacing:-3}}>
      SAME ORDER.<br/>DIFFERENT TOTAL.
    </div>
    <div style={{position:'absolute',left:80,top:690,width:550,height:740,
      background:'#FFFCF4',border:`6px solid ${ink}`,borderRadius:8,boxShadow:'12px 16px 0 #142b3818'}}>
      <div style={{position:'absolute',left:40,top:40,fontSize:30,fontWeight:800}}>ILLUSTRATIVE RECEIPT</div>
      <div style={{position:'absolute',left:40,top:145,fontSize:44}}>Order <b style={{marginLeft:136}}>€20</b></div>
      <div style={{position:'absolute',left:40,top:246,fontSize:43,color:red,opacity:fee,
        transform:`translateY(${12*(1-fee)}px)`}}>Service fee <b>+€12</b></div>
      <div style={{position:'absolute',left:40,right:40,top:347,borderTop:`3px dashed ${ink}`}}/>
      <PaperHingeReveal frame={frame} startFrame={Math.round(3.35*fps)} durationFrames={Math.round(.65*fps)}
        left={40} top={410} width={460} height={250} amountSize={115} labelTop={170} labelSize={29}
        before={{amount:'€20',label:'BEFORE FEE'}} after={{amount:'€32',label:'TOTAL INCLUDING FEE'}}
        ink={ink} afterInk={teal} paperColor="#FFFCF4" updatedPaperColor="#FFFCF4"/>
    </div>
    <div style={{position:'absolute',right:-127.5,top:1920-350*646/360}}>
      <OurbitesHostConceptC width={646} height={646*520/360} pose="neutral"
        {...observerAt(seconds,receiptObserverPerformance)}/>
    </div>
    <div style={{position:'absolute',left:80,top:1540,width:540,fontSize:49,fontWeight:750,
      opacity:interpolate(seconds,[4.9,5.25],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp'})}}>
      The order stayed €20.<br/><span style={{color:red}}>The fee changed the total.</span>
    </div>
    <div style={{position:'absolute',left:80,bottom:60,width:470,fontSize:24,color:'#657477'}}>
      SYNTHETIC SCENARIO · SILENT · NO REAL COMPANY CLAIM
    </div>
  </AbsoluteFill>;
};

/** Face-only expression gate; all bodies use the identical neutral pose. */
export const HostConceptCExpressionSheet:React.FC=()=>{
  const expressions:ObserverExpression[]=['neutral','skeptical','concerned','understood'];
  return <AbsoluteFill style={{background:'#FAF7EE',color:'#142B38',fontFamily:'Arial, sans-serif'}}>
    <div style={{position:'absolute',left:70,top:70,fontSize:43,fontWeight:800}}>CONCEPT C / OBSERVER ACTING</div>
    {expressions.map((expression,i)=><div key={expression} style={{position:'absolute',
      left:65+(i%2)*520,top:245+Math.floor(i/2)*770}}>
      <OurbitesHostConceptC width={410} height={592} expression={expression}/>
      <div style={{textAlign:'center',fontSize:35,marginTop:22}}>{expression.toUpperCase()}</div>
    </div>)}
    <div style={{position:'absolute',bottom:70,left:70,fontSize:25}}>SAME DESIGN · INDEPENDENT FACIAL PERFORMANCE · DRAFT</div>
  </AbsoluteFill>;
};
