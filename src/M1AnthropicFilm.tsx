import React from 'react';
import {AbsoluteFill, Audio, Img, Easing, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {OurbitesHost} from './OurbitesHost';
import episode from '../episodes/002/m1-episode.json';
import {WordCaptionOverlay} from './framework/captions/WordCaptionOverlay';
import type {WordCaptionCue} from './framework/captions/word-captions';
import {EditorialMediaFrame} from './framework/motion/EditorialMediaFrame';
import {m1BackgroundAt} from './m1-background';
import {EditorialGrid} from './framework/motion/EditorialGrid';
import {scenePalette} from './framework/scene-kit';
import {OurbitesHostConceptC} from './framework/characters/OurbitesHostConceptC';
import {observerAt} from './framework/characters/concept-c-observer';
import {m1ObserverLayout, m1ObserverPerformance, m1BodyAt} from './m1-observer';

const ink = scenePalette.ink;
const teal = scenePalette.teal;
const cream = scenePalette.paper;
const orange = '#D8503D';
const motion = Easing.bezier(.22, .05, .25, 1);
const arrive = Easing.bezier(.16, .75, .22, 1);
const phase = (t: number, start: number, end: number, easing = motion) =>
  interpolate(t, [start, end], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing});

/** One nine-month accounting entry. Times are local review-scene seconds. */
export const m1PressPose = (t: number) => {
  const feed = phase(t, .6, 2.4);
  const print = phase(t, 1.8, 3.4);
  const travel = phase(t, 3.4, 5.8, arrive);
  const retreat = phase(t, 3.8, 5.5);
  const angle = -.5 + feed * Math.PI * 2;
  const crank = {x: 590 + Math.cos(angle) * 60, y: 1050 + Math.sin(angle) * 60};
  // One sheet persists from the roller mouth to the ledger pocket.
  const u = 1 - travel;
  const x = u*u*u*440 + 3*u*u*travel*450 + 3*u*travel*travel*730 + travel*travel*travel*730;
  const y = u*u*u*1135 + 3*u*u*travel*900 + 3*u*travel*travel*780 + travel*travel*travel*740;
  return {
    feed, print, travel, retreat, crank, angle,
    sheet: {x: t < 3.4 ? 440 : x, y: t < 3.4 ? 920 + 215 * print : y,
      scale: 1 - .18 * travel, rotation: -10 * Math.sin(Math.PI * travel)},
    ledger: phase(t, 2.8, 4.2),
    caveat: phase(t, 6.2, 6.6),
  };
};

export const m1PressFraming = (seconds: number) => {
  const pan = phase(seconds,3.3,5.9);
  return {zoom:1.06-.06*pan,x:18*(1-pan),y:24*(1-pan)};
};
export const m1PressInputPose = (feed: number) => ({
  x:440-25*Math.sin(feed*Math.PI),y:540+380*feed,scale:.8,angle:-7*(1-feed),
});

/** Match the same charge card across the cut, including both world cameras.
 * The following scene retains its accepted feed/print/flight mechanism.
 */
export const m1ChargeApproach = (seconds: number) => {
  const entry=m1PressInputPose(0), camera=m1PressFraming(0);
  const screenX=540+(entry.x+camera.x-540)*camera.zoom;
  const screenY=780+(entry.y+camera.y-780)*camera.zoom-300;
  const end={x:540+(screenX-540)/1.08,y:800+(screenY-540)/1.08,
    scale:entry.scale*camera.zoom/1.08};
  const travel=phase(seconds,4.1,5.5),settle=phase(seconds,0,.8);
  return {x:540+(end.x-540)*travel,y:820+330*settle+(end.y-1150)*travel,
    scale:1.14-.24*settle+(end.scale-.9)*travel,angle:entry.angle*travel};
};

export const M1PressLedgerScene: React.FC<{localSeconds?: number; integrated?: boolean}> = ({localSeconds, integrated = false}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = localSeconds ?? frame / fps;
  const s = m1PressPose(t);
  const camera=m1PressFraming(t), input=m1PressInputPose(s.feed);
  const actor = {x: 730, y: 1080, width: 250};
  const machineX = -850 * s.retreat;
  const ledgerX = 400 * (1-s.ledger);
  return <AbsoluteFill style={{backgroundColor: integrated ? 'transparent' : cream, color: ink, fontFamily: 'Arial, sans-serif'}}>
    <svg viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0, width: '100%', height: '100%'}}>
      <defs>
        <pattern id="m1-grid" width="72" height="72" patternUnits="userSpaceOnUse">
          <path d="M72 0H0V72" fill="none" stroke={ink} strokeWidth="1" opacity=".055"/>
        </pattern>
        <clipPath id="m1-output"><rect x="0" y={t<3.4 ? 950 : 0} width="1080" height="1920"/></clipPath>
      </defs>
      {!integrated && <rect width="1080" height="1920" fill="url(#m1-grid)"/>}
      <g opacity={integrated ? 0 : 1}>
      <text x="72" y="110" fontSize="30" fontWeight="800" letterSpacing="3">OURBITES / ANTHROPIC</text>
      <text x="72" y="170" fontSize="27">Nine months ended September 30, 2026</text>
      <text x="72" y="270" fontSize="58" fontWeight="900">Follow the accounting entry.</text>
      <text x="72" y="325" fontSize="27" fill={teal}>Illustrative mechanism</text>
      </g>
      <g transform={integrated ? `translate(540 780) scale(${camera.zoom}) translate(-540 -780) translate(${camera.x} ${camera.y})` : undefined}>

      <g transform={`translate(${ledgerX} 0)`} opacity={s.ledger}>
        <rect x="480" y="390" width="530" height="510" rx="10" fill="#142B3815" transform="translate(10 14)"/>
        <rect x="480" y="390" width="530" height="510" rx="10" fill="#FFFEF9" stroke={ink} strokeWidth="4"/>
        <text x="520" y="450" fontSize="27" fontWeight="800">REPORTED NET LOSS</text>
        <text x="520" y="550" fontSize="80" fontWeight="900">$104.04B</text>
        <path d="M520 585H970" stroke={ink} strokeWidth="3"/>
        <text x="520" y="630" fontSize="24" fill={teal}>INCLUDES THIS CHARGE</text>
        <rect x="525" y="655" width="430" height="190" rx="6" fill="#DBE8DF" stroke={teal} strokeWidth="2"/>
      </g>

      <g opacity={(1-s.retreat)*(1-phase(t,2.1,2.4))} transform={`translate(${machineX} 0)`}>
        {integrated ? <Slip {...input} charged source={false}/> : <g transform={`translate(${440-25*Math.sin(s.feed*Math.PI)} ${540+380*s.feed}) rotate(${-7*(1-s.feed)})`}>
          <rect x="-180" y="-90" width="360" height="200" fill={integrated ? '#FFFEF9' : '#D8E5D4'} stroke={ink} strokeWidth="4"/>
          <text textAnchor="middle" y="-25" fontSize={integrated ? 27 : 33} fontWeight="800">{integrated ? 'FAIR-VALUE CHARGE' : 'FINANCING'}</text>
          <text textAnchor="middle" y="25" fontSize={integrated ? 45 : 29} fill={integrated ? orange : ink}>{integrated ? '$94.32B' : 'Fair value rises'}</text>
          <path d="M-130 65H130" stroke={teal} strokeWidth="4"/>
        </g>}
      </g>

      <g clipPath="url(#m1-output)" opacity={phase(t,1.65,1.8)}>
        <g transform={`translate(${s.sheet.x} ${s.sheet.y}) scale(${s.sheet.scale}) rotate(${s.sheet.rotation})`}>
          <rect x="-225" y="-105" width="450" height="210" rx="5" fill="#142B3820" transform={`translate(${8+12*Math.sin(s.travel*Math.PI)} ${12+12*Math.sin(s.travel*Math.PI)})`}/>
          <rect x="-225" y="-105" width="450" height="210" rx="5" fill="#FFFEF9" stroke={ink} strokeWidth="4"/>
          <text textAnchor="middle" y="-50" fontSize="27" fontWeight="800">FAIR-VALUE CHARGE</text>
          <text textAnchor="middle" y="35" fontSize="73" fontWeight="900" fill={orange}>$94.32B</text>
          <text textAnchor="middle" y="80" fontSize="24">Convertible financing</text>
        </g>
      </g>

      <g transform={`translate(${machineX} 0)`} opacity={1-s.retreat}>
        <ellipse cx="440" cy="1260" rx="270" ry="30" fill={ink} opacity=".13"/>
        <path d="M210 875L255 830H675L700 875V975H210Z" fill="#78958D" stroke={ink} strokeWidth="5"/>
        <rect x="210" y="875" width="490" height="100" rx="10" fill={teal} stroke={ink} strokeWidth="5"/>
        <rect x="225" y="855" width="465" height="45" rx="23" fill="#C1D2C8" stroke={ink} strokeWidth="4"/>
        <text x="455" y="945" textAnchor="middle" fontSize="30" fontWeight="800" fill={cream}>ACCOUNTING ENTRY</text>
        <path d="M250 975L230 1240M660 975L680 1240" stroke={ink} strokeWidth="18"/>
        <path d="M665 950V1050H590" stroke={ink} strokeWidth="16" fill="none"/>
        <line x1="590" y1="1050" x2={s.crank.x} y2={s.crank.y} stroke={ink} strokeWidth="15" strokeLinecap="round"/>
        <circle cx={s.crank.x} cy={s.crank.y} r="17" fill="#C58B59" stroke={ink} strokeWidth="4"/>
      </g>
      <g opacity={phase(t,5.7,5.95)}>
        <path d="M515 815Q740 837 965 815V890H515Z" fill="#DBE8DF" stroke={teal} strokeWidth="3"/>
        <text x="740" y="870" textAnchor="middle" fontSize="25" fontWeight="700">Other entries also contribute</text>
      </g>
      {integrated && <text x="520" y="940" fontSize="22" fill={ink} opacity={s.retreat}>SEC S-1/A · p. 27 + cash flows</text>}
      {integrated && <path d="M520 915H970" fill="none" stroke={teal} strokeWidth="4"
        strokeDasharray={450} strokeDashoffset={450*(1-phase(t,6,6.6))} opacity={phase(t,5.9,6.1)}/>}
      <g opacity={s.caveat}>
        <path d="M72 1200H660" stroke={teal} strokeWidth="5"/>
        <text x="72" y="1270" fontSize="36" fontWeight="800">This charge</text>
        <text x="72" y="1330" fontSize="36">creates no cash payment.</text>
      </g>
      </g>
      <path d="M72 1440H1008" stroke={ink} strokeWidth="2" opacity=".2"/>
    </svg>
    {!integrated && <div style={{position: 'absolute', left: actor.x, top: actor.y, width: actor.width}}>
      <OurbitesHost width={actor.width} height={actor.width*520/360}
        pose="explain" poseFrom="think" poseBlend={phase(t,3.4,4.2)}
        gazeX={-5} gazeY={t<3.4 ? -2 : -7}/>
    </div>}
    {!integrated && <div style={{position:'absolute',left:72,top:1510,width:936,fontSize:38,fontWeight:700,lineHeight:1.3}}>
      {t<3.4 ? 'A financing revaluation enters the accounts.' : t<6.2 ? 'One charge explains most of the gap.' : 'Accounting charges and cash flows answer different questions.'}
    </div>}
    {!integrated && <div style={{position:'absolute',left:72,top:1740,width:936,fontSize:26,lineHeight:1.5}}>
      SEC S-1/A · Nov 10, 2026 · p. 27<br/>
      Visual review · silent · {episode.scenes.find(scene=>scene.id==='press')?.id} scene
    </div>}
  </AbsoluteFill>;
};

// Review-only cue clock. These are authored scene boundaries, NOT word alignment.
// Pass a new cue array after the final WAV has been accepted and aligned.
export const M1_REVIEW_CUES = [0, 4.9, 8.9, 14.9, 20.3, 26.6, 33.7];
export const m1FilmShotAt = (seconds: number, cues: readonly number[] = M1_REVIEW_CUES) => {
  if (cues.length !== 7 || cues[0] !== 0 || cues.some((v, i) => !Number.isFinite(v) || (i > 0 && v <= cues[i - 1]))) {
    throw new Error('M1 requires seven finite, increasing cue boundaries starting at zero');
  }
  const shot = Math.max(0, Math.min(5, cues.findIndex((end, i) => i > 0 && seconds < end) - 1));
  const index = seconds >= cues[6] ? 5 : shot;
  return {index, seconds: Math.max(0, seconds - cues[index]), duration: cues[index + 1] - cues[index]};
};

const Slip: React.FC<{x: number; y: number; scale?: number; angle?: number; charged?: boolean; source?: boolean}> =
  ({x, y, scale = 1, angle = 0, charged = false, source = true}) => <g transform={`translate(${x} ${y}) scale(${scale}) rotate(${angle})`}>
    <rect x="-225" y="-105" width="450" height="210" rx="5" fill={ink} opacity=".12" transform="translate(9 12)"/>
    <rect x="-225" y="-105" width="450" height="210" rx="5" fill={charged ? '#FFFEF9' : '#D8E5D4'} stroke={ink} strokeWidth="4"/>
    <text y="-50" textAnchor="middle" fontSize="27" fontWeight="800">{charged ? 'FAIR-VALUE CHARGE' : 'FINANCING'}</text>
    <text y="25" textAnchor="middle" fontSize={charged ? 73 : 37} fontWeight="900" fill={charged ? orange : teal}>{charged ? '$94.32B' : 'Outstanding notes'}</text>
    <text y="80" textAnchor="middle" fontSize="24">{charged ? 'Convertible financing' : 'Fair value can change'}</text>
    {source && <text y="145" textAnchor="middle" fontSize="22" fill={ink}>SEC S-1/A · MD&amp;A</text>}
  </g>;

/** The notes card arrives in the next shot at the same pose and camera scale. */
export const m1FinancingPose=(seconds:number,duration:number)=>{
  const enter=phase(seconds,.1,1.2,arrive),exit=phase(seconds,duration-.95,duration-.15);
  return {x:800-260*enter,y:1000-60*enter-120*exit,
    scale:.85+.43*enter-.14*exit,angle:-11*(1-enter)};
};

type FilmProps = {audioSrc?: string | null; cues?: number[]; captionWords?: WordCaptionCue[]; hostVariant?: 'classic'|'concept-c'};

/** One continuous six-shot working cut. Final voice/caption approval stays separate. */
export const M1AnthropicFilm: React.FC<FilmProps> = ({audioSrc = null, cues = M1_REVIEW_CUES, captionWords = [], hostVariant='concept-c'}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const shot = m1FilmShotAt(t, cues);
  const n = shot.index;
  const s = shot.seconds;
  const p = s / shot.duration;
  const beat = (start: number, end: number) => phase(s, start, end);
  // The host has its own lower-right presentation space. Only the world moves.
  const zooms = [1.12-.06*beat(0,3.5), 1.04,
    1.04+.04*beat(.4,2.4)+.08*beat(3.1,4)-.08*beat(4.3,5.5),
    1, 1.08-.04*beat(0,2.2), 1.06];
  const zoom = zooms[n];
  const hostPose = n===0 ? (s<2.8?'react':'think') : n===2 && s>2.8 ? 'react' : n===4 ? 'react' : n===5 ? 'think' : 'explain';
  const background=m1BackgroundAt(t,cues);
  const observer=observerAt(t,m1ObserverPerformance(cues));
  const body=m1BodyAt(t,cues);
  return <AbsoluteFill style={{backgroundColor: cream, color: ink, fontFamily: 'Arial, sans-serif'}}>
    <EditorialGrid {...background} textureOpacity={.72} bottomFade={false}/>
    {n===0 && <div style={{position:'absolute',inset:0,
      opacity:phase(s,.55,1.05)*(1-phase(s,3.3,3.8)),transform:`translateX(${-130*phase(s,3.3,3.8)}px)`}}>
      <div style={{position:'absolute',left:72,top:650,fontSize:23,color:'#BDD2D1',fontWeight:700}}>ARCHIVE · ANTHROPIC VISIT · OCT 2024</div>
      <EditorialMediaFrame style={{left:72,top:690,width:936,height:350}}>
      <div style={{width:'100%',height:'100%',clipPath:`inset(0 ${100*(1-phase(s,.55,1.05,arrive))}% 0 0)`}}>
        <Img src={staticFile('episodes/002/media/anthropic-visit-2024.jpg')}
          style={{width:'100%',height:'100%',objectFit:'cover',objectPosition:'50% 30%',
            transform:`scale(${1.07-.07*phase(s,.6,3)})`}}/>
      </div>
      </EditorialMediaFrame>
      <div style={{position:'absolute',left:72,top:1053,fontSize:20,color:'#BDD2D1'}}>Alecsandra Dragoi / DSIT · Crown © · CC BY 2.0 · crop</div>
    </div>}
    <svg viewBox="0 0 1080 1920" style={{position:'absolute',inset:0,width:'100%',height:'100%'}}>
      <defs>
        <pattern id="film-grid" width="72" height="72" patternUnits="userSpaceOnUse"><path d="M72 0H0V72" fill="none" stroke={ink} strokeWidth="1" opacity=".045"/></pattern>
        <clipPath id="film-page"><rect x="215" y="480" width="680" height="690"/></clipPath>
      </defs>

      <g transform={`translate(540 540) scale(${zoom}) translate(-540 -800)`} opacity={n===0?1-phase(s,shot.duration-.9,shot.duration-.15):1}>

      {n === 0 && <>
        <defs><clipPath id="m1-hook-type"><rect x="70" y="400" width="940" height="380"/></clipPath></defs>
        <g clipPath="url(#m1-hook-type)">
          <text x="90" y="515" fill="#BDD2D1" fontSize="39" fontWeight="800" letterSpacing="2"
            transform={`translate(0 ${55*(1-beat(.08,.5))})`} opacity={beat(.08,.5)}>REPORTED NET LOSS</text>
          <text x="78" y="700" fill="#FFFEF9" fontSize="164" fontWeight="900" letterSpacing="-8"
            transform={`translate(0 ${180*(1-phase(s,.28,.98,arrive))})`}>$104.04B</text>
        </g>
        <text x="90" y="790" fill="#BDD2D1" fontSize="27">9 MONTHS · SEP 30, 2026</text>
        <path d="M90 830H925" stroke="#445552" strokeWidth="6"/>
        <path d="M90 830H925" stroke={orange} strokeWidth="9" strokeDasharray={835}
          strokeDashoffset={835*(1-phase(s,1.05,1.9,arrive))}/>
        <text x="90" y="885" fill="#BDD2D1" fontSize="23">SEC S-1/A · p. 27</text>
        <g transform={`translate(${165*(1-beat(3.55,4.35))} ${50*(1-beat(3.55,4.35))})`}
          opacity={beat(3.55,4.1)}>
          <path d="M120 1000H900V1160H120Z" fill="#3A4C48"/>
          <path d="M120 1000H900V1160H120Z" fill="none" stroke="#A2B6AC" strokeWidth="3"/>
          <text x="165" y="1090" fill="#FFFEF9" fontSize="53" fontWeight="800">FINANCING</text>
          <path d="M745 1080H840M815 1055L840 1080L815 1105" stroke="#AAD2C8" strokeWidth="7" fill="none"/>
        </g>
      </>}

      {n === 1 && <>
        <g transform={`translate(${-90*(1-phase(s,.08,.8,arrive))} 0)`} opacity={beat(.02,.4)*(1-beat(shot.duration-.9,shot.duration-.2))}>
          <text x="90" y="500" fontSize="84" fontWeight="900" letterSpacing="-3">FINANCING</text>
          <text x="95" y="590" fontSize="58" fill={teal} fontFamily="Georgia,serif" fontStyle="italic"
            opacity={beat(.55,1)}>tied to company value.</text>
        </g>
        <path d="M100 640H945" stroke={teal} strokeWidth="6" strokeDasharray={845}
          strokeDashoffset={845*(1-phase(s,.65,1.3,arrive))}/>
        <path d="M170 1000C110 790 300 700 420 815" fill="none" stroke={teal} strokeWidth="5"
          strokeDasharray="8 14" opacity={.35*beat(.8,1.4)}/>
        <Slip {...m1FinancingPose(s,shot.duration)}/>
      </>}

      {n === 2 && <>
        <g opacity={beat(.2,.7)*(1-beat(4.1,5.3))}>
        <text x="100" y="500" fontSize="32" fontWeight="800">COMPANY VALUE</text>
        <text x="590" y="500" fontSize="32" fontWeight="800">NOTE FAIR VALUE</text>
        <path d="M100 990H940M100 800H940M100 610H940" stroke={ink} strokeWidth="3" strokeDasharray="10 16" opacity=".1"/>
        <path d="M150 970C250 950 290 680 460 615" fill="none" stroke={teal} strokeWidth="16"
          strokeLinecap="round" strokeDasharray={560} strokeDashoffset={560*(1-phase(s,.2,1.8,arrive))}/>
        <path d="M590 970C690 950 730 680 900 615" fill="none" stroke={orange} strokeWidth="16"
          strokeLinecap="round" strokeDasharray={560} strokeDashoffset={560*(1-phase(s,.9,2.5,arrive))}/>
        <path d="M500 640L550 640M532 622L550 640L532 658" fill="none" stroke={ink} strokeWidth="5"
          opacity={beat(1,1.5)}/>
        <text x="100" y="1040" fontSize="26" fill={teal}>Direction only · no scale</text>
        </g>
        <Slip {...m1ChargeApproach(s)} charged={s>=2.8}/>
      </>}

      {n === 5 && <>
        <g opacity={1-beat(2.5,3.2)} transform={`translate(${-80*(1-phase(s,0,.7,arrive))} 0)`}>
          <text x="95" y="520" fontSize="62" fontWeight="900">COMPANY VALUE ↑</text>
          <path d="M110 580H910" stroke={teal} strokeWidth="6" strokeDasharray={800}
            strokeDashoffset={800*(1-beat(.2,.8))}/>
          <text x="95" y="700" fontSize="57" fontWeight="900" fill={orange}>REPORTED EARNINGS ↓</text>
          <text x="100" y="780" fontSize="24">SEC S-1/A · MD&amp;A · fair-value change</text>
        </g>
        <g opacity={beat(2.55,3.1)} transform={`translate(0 ${95*(1-phase(s,2.55,3.5,arrive))})`}>
          <text x="95" y="650" fontSize="94" fontWeight="900" letterSpacing="-3">LASTING</text>
          <text x="90" y="820" fontSize="145" fill={teal} fontFamily="Georgia,serif" fontStyle="italic">profit?</text>
          <path d="M100 880H700" stroke={orange} strokeWidth="9" strokeDasharray={600}
            strokeDashoffset={600*(1-phase(s,3.3,4,arrive))}/>
        </g>
      </>}
      </g>
    </svg>

    {n===4 && <>
      <div style={{position:'absolute',left:72,top:190,fontSize:37,fontWeight:900,letterSpacing:1,
        transform:`translateY(${35*(1-phase(s,0,.5,arrive))}px)`}}>COMPUTE + INFRASTRUCTURE</div>
      <EditorialMediaFrame style={{left:72,top:280,width:936,height:670,opacity:phase(s,.02,.4),
        transform:`perspective(1800px) rotateY(${-4*(1-phase(s,.1,1))}deg)`}}>
      <div style={{width:'100%',height:'100%',clipPath:`inset(${100*(1-phase(s,.05,.7,arrive))}% 0 0 0)`}}>
        <Img src={staticFile('episodes/002/media/nasa-pleiades-2008.jpg')}
          style={{width:'100%',height:'100%',objectFit:'cover',objectPosition:'60% 50%',
            transform:`scale(${1.12-.12*phase(s,0,3.7)}) translateX(${-16*phase(s,0,3.7)}px)`}}/>
      </div>
      </EditorialMediaFrame>
      <div style={{position:'absolute',left:108,top:650,width:754,padding:'20px 30px',boxSizing:'border-box',
        background:'#FFFEF9',border:`3px solid ${orange}`,boxShadow:'12px 16px 0 #142B3826',
        opacity:phase(s,.9,1.3),transform:`translate(${140*(1-phase(s,.9,1.9,arrive))}px, ${150*(1-phase(s,.9,1.9,arrive))}px) rotate(${-4*(1-phase(s,.9,1.9,arrive))}deg)`}}>
        <div style={{fontSize:29,fontWeight:800}}>NINE-MONTH EXPENSE</div>
        <div style={{fontSize:120,fontWeight:900,color:orange,letterSpacing:-5}}>$18.81B</div>
        <div style={{fontSize:25}}>Compute + infrastructure · Sep 30, 2026</div>
      </div>
      <div style={{position:'absolute',left:108,top:940,fontSize:22,fontWeight:700,background:'#FFFEF9',padding:'6px 12px',opacity:phase(s,1.7,1.9)}}>SEC S-1/A · p. 27</div>
      <div style={{position:'absolute',left:72,top:1000,fontSize:23,fontWeight:700}}>Illustrative infrastructure · NASA, 2008 · not Anthropic</div>
      <div style={{position:'absolute',left:72,top:1034,fontSize:21}}>Photo: Marco Librero / NASA Ames · cropped</div>
    </>}
    {n===5 && <div style={{position:'absolute',left:72,top:660,width:460,height:440,
      opacity:phase(s,3.15,3.8),transform:`translateY(${65*(1-phase(s,3.15,4,arrive))}px)`}}>
      <Img src={staticFile('episodes/002/media/anthropic-archive-cutout.png')} style={{width:420,height:420,
        objectFit:'contain',objectPosition:'50% 100%',filter:'drop-shadow(8px 10px 8px #142B3826)'}}/>
      <div style={{fontSize:18,whiteSpace:'nowrap'}}>Edited archive 2024 · Dragoi / DSIT · CC BY 2.0</div>
    </div>}
    {n===3 && <div style={{position:'absolute',inset:0,transform:'translateY(-300px)'}}>
      <M1PressLedgerScene localSeconds={Math.min(9.99,p*10)} integrated/>
    </div>}
    {hostVariant==='concept-c' ? <div style={{position:'absolute',left:m1ObserverLayout.left,top:m1ObserverLayout.top,width:m1ObserverLayout.width}}>
      <OurbitesHostConceptC width={m1ObserverLayout.width} height={m1ObserverLayout.height} faceStrokeScale={m1ObserverLayout.faceStrokeScale} gestureStyle="observer" {...body} {...observer}/>
    </div> : <div style={{position:'absolute',left:620,top:1420,width:440}}>
      <OurbitesHost width={440} height={440*520/360} pose={hostPose}
        gazeX={(n===0 && s>=2.8)||(n===5 && p>.7)?0:-6} gazeY={n===5 && p>.7?0:-8}
        poseFrom={n===0 && s>=2.8?'react':n===2 && s>2.8?'explain':'neutral'}
        poseBlend={(n===0||n===2)&&s>=2.8?beat(2.8,3.2):beat(0,.4)}/>
    </div>}
    <div style={{position:'absolute',left:72,top:70,fontSize:36,fontWeight:900,letterSpacing:3,color:n===0?'#FFFEF9':ink}}>OURBITES</div>
    <WordCaptionOverlay track={{words:captionWords}} sourceTimeSeconds={t} top={m1ObserverLayout.captionTop} tone={n===0?'dark':'light'}/>
    {audioSrc && <Audio src={staticFile(audioSrc)}/>}
  </AbsoluteFill>;
};
