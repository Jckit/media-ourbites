import React from 'react';
const range=(n:number)=>Array.from({length:n},(_,i)=>i);
const ink='#10283C', cream='#FFF1CA', gold='#F9B35C';
const url=(id:string)=>`url(#desk-${id})`;
const palette={
  night:['#091C34','#0B1E35','#0A1F3500'],
  column:['#112E45','#226273','#184456','#0F2639'],
  brass:['#A05229','#FFC96F','#FFF1B6','#D18442','#713A29'],
  deck:['#E99660','#BB603F','#824437','#4D3740'],
  leather:['#102E3B','#256064','#133D4D'],
  coffee:['#381D29','#713C32','#B35D3A'],
};
export const DeskFinishes=()=><>
  {Object.entries(palette).map(([id,colors])=><linearGradient key={id} id={`desk-${id}`}
    x2={['brass','column','steel'].includes(id)?1:0} y2={['brass','column','steel'].includes(id)?0:1}>
    {colors.map((c,i)=><stop key={i} offset={i/(colors.length-1)} stopColor={c}/>)}
  </linearGradient>)}
  <pattern id="desk-grain" width="591" height="126" patternUnits="userSpaceOnUse" patternTransform="rotate(-13)">
    <path d="M0 0H591M0 121H591" stroke="#4E2830" strokeWidth="6"/>
    <path d="M0 5H591M0 68Q134 70 223 42T412 51Q456 67 591 68M0 91Q138 96 233 79T412 81Q440 89 591 91M0 16H591" fill="none" stroke="#FFC689" strokeWidth="3"/>
    <ellipse cx="310" cy="51" rx="65" ry="12" fill="none" stroke="#482033" strokeWidth="6"/>
  </pattern>
</>;
const Wood=()=> <>
  <rect x="-500" y="-200" width="2200" height="2500" fill={url('deck')}/>
  <rect x="-500" y="-200" width="2200" height="2500" fill={url('grain')} opacity=".42"/>
</>;

type DeskProps = {
  seconds:number;
  angle?:number;
  coffee?:boolean;
  paperOffset?:number;
  penPosition?:readonly [number,number];
  /** Supply a single DeskFinishes in the parent when combining multiple sets. */
  includeDefs?:boolean;
};

export const DocumentDesk=({
  seconds:s,angle=-8+s*.58,coffee=true,paperOffset=0,penPosition=[940,1085],includeDefs=true,
}:DeskProps)=><g>
  {includeDefs&&<defs><DeskFinishes/></defs>}
  <Wood/>
  <rect width="1080" height="215" fill={url('night')} opacity=".65"/>
  <g transform={`rotate(${angle} 540 800)`}>
    <rect x="41" y="146" width="1032" height="1428" rx="60" fill={ink} opacity=".53"/>
    <rect x="24" y="116" width="1032" height="1428" rx="60" fill={url('leather')} stroke={ink} strokeWidth="9"/>
    <rect x="48" y="139" width="984" height="1382" rx="44" stroke="#E3AE6A" strokeDasharray="9 7" strokeWidth="4" fill="none"/>
    <path d="M56 324V188Q56 150 94 150H230ZM849 150H977Q1026 150 1026 190V324Z" fill={url('brass')} stroke={ink} strokeWidth="6"/>
    <g transform={`translate(${paperOffset} 892) rotate(19)`}>
      {[0,1,2].map(i=><g key={i} transform={`rotate(${i*6} 0 220)`}>
        <rect x="-348" width="497" height="755" fill={cream} stroke="#8E5744" strokeWidth="5"/>
        {range(12).map(j=><path key={j} d={`M-320 ${40+45*j}H107`} stroke="#668588" strokeWidth="5"/>)}
        <path d="M67 28V656" stroke="#C56649" strokeWidth="4"/>
      </g>)}
    </g>
    <g transform={`translate(${penPosition[0]} ${penPosition[1]}) rotate(24)`}>
      <path d="M8 -42V505" stroke={ink} strokeWidth="55" opacity=".5" strokeLinecap="round"/>
      <rect x="-23" width="46" height="490" rx="17" fill={url('column')} stroke={ink} strokeWidth="4"/>
      <path d="M-23 23L-31 -28 0 -99 31 -28 23 23ZM-25 58H25V89H-25ZM-28 290H28V317H-28Z" fill={url('brass')} stroke={ink} strokeWidth="4"/>
      <path d="M0 -89V-28" stroke={ink} strokeWidth="4"/><circle cy="-27" r="7" fill={ink}/>
    </g>
  </g>
  <g transform="translate(260 1809) rotate(-13)">
    <path d="M-530 -160H530V322H-530Z" fill={cream} stroke={ink} strokeWidth="12"/>
    {range(8).map(i=><path key={i} d={`M-480 ${-109+i*54}H484`} stroke="#64A097" strokeWidth="4"/>)}
    <path d="M56 -160V322M93 -160V322M281 -160V322" stroke="#CE6A44" strokeWidth="6"/>
  </g>
  {coffee&&<g transform="translate(941 102) rotate(-17)">
    <ellipse cx="22" cy="27" rx="159" ry="155" fill={ink} opacity=".47"/>
    <circle r="149" fill="#F9DDA9" stroke={ink} strokeWidth="7"/>
    <circle r="126" fill="#C77C4E" stroke="#FFF1C6" strokeWidth="9"/>
    <path d="M67 -30Q214 -44 178 26Q162 51 84 41" fill="none" stroke={cream} strokeWidth="32"/>
    <circle r="102" fill={url('coffee')} stroke={cream} strokeWidth="17"/>
    <path d="M-72 34Q-37 95 39 61Q-32 78 -72 34" fill="#F6CC8F"/>
    {range(3).map(i=><path key={i} d={`M${-55+i*42} 24q${41*Math.sin(s*3+i)} -60 0 -126t-20 -123`} stroke={cream} opacity=".41" strokeWidth="9" fill="none"/>)}
  </g>}
</g>;
