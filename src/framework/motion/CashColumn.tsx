import React from 'react';

// Measure the front edge only. The identical sliver of paper above both
// columns is perspective, and never changes the scale of the comparison.
export function cashHeight(value:number,ceiling:number,height:number,progress:number){
  if(![value,ceiling,height,progress].every(Number.isFinite)||ceiling<=0||height<=0||
    value<0||value>ceiling||progress<0||progress>1)throw Error('Check cash column scale');
  return height*value/ceiling*progress;
}

// Use inside a shared SVG with one PressFinishes definition for banknote stock.
export function CashColumn({x,base,width,height}:{x:number;base:number;width:number;height:number}){
  if(height<=0)return null;
  const w=width-47;
  return <g transform={'translate('+x+' '+(base-height)+')'}>
    <rect width={w} height={height} fill="url(#eb-edge)"/>
    <path d={'M'+w+' 0l47 -18v'+height+'l-47 18Z'} fill="url(#eb-edge)"/>
    <path d={'M'+w+' 0l47 -18v'+height+'l-47 18Z'} fill="#142d24" opacity=".58"/>
    <rect x={w*.4} width={w*.2} height={height} fill="url(#eb-strap)"/>
    {Array.from({length:Math.floor(height/48)},(_,i)=>
      <path key={i} d={'M0 '+(height-48*(i+1))+'h'+w+'l47 -18'} stroke="#352d1d" opacity=".68" strokeWidth="4"/>)}
    <g transform="matrix(1 0 -.94 .36 47 -18)">
      <rect width={w} height="50" fill="#d2deb1" stroke="#183320" strokeWidth="4"/>
      <rect x="7" y="6" width={w-14} height="38" fill="url(#eb-engraving)" stroke="#315646" strokeWidth="4"/>
      {[.19,.81].map(f=><ellipse key={f} cx={w*f} cy="25" rx="33" ry="17" fill="#375635"/>)}
      <rect x={w*.4} width={w*.2} height="50" fill="url(#eb-strap)"/>
    </g>
  </g>;
}
