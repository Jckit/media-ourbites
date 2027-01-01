import React from 'react';
import {inks,planReel,type ReelDirection,type ReelWord} from './reel-direction';
import type {WordCaptionCue} from './word-captions';

type Template={fontFile:string;fontSize:number;maxWidth:number;maxCharacters:number;baseline:number;
  color:string;numberColor:string;outline:string;strokeWidth:number};


// Measure the complete phrase before revealing ink. Reserve overhang and outline
// on both edges, including when a second row arrives later in the read.
function typeset(lines:ReelWord[][],template:Template){
  const ctx=document.createElement('canvas').getContext('2d');
  if(!ctx)throw Error('Missing canvas for caption measurement');
  const base=template.fontSize;
  const family='"'+template.fontFile+'"';
  const rows=lines.map(line=>{
    let x=0,ascent=0,descent=0;
    const run=line.map(word=>{
      const size=base*word.scale;
      ctx.font=size+'px '+family;
      const m=ctx.measureText(word.text);
      const left=x+Math.max(0,m.actualBoundingBoxLeft);
      x=left+Math.max(m.width,m.actualBoundingBoxRight)+base*.15;
      ascent=Math.max(ascent,m.actualBoundingBoxAscent);
      descent=Math.max(descent,m.actualBoundingBoxDescent,word.look==='flourish'||word.look==='rise'?24:0);
      return {word,left,size,family,width:m.width};
    });
    return {run,width:x-base*.15,ascent,descent};
  });
  const height=rows.reduce((s,r)=>s+r.ascent+r.descent+18,0)-18;
  const zoom=Math.min(1,(template.maxWidth-30)/Math.max(...rows.map(r=>r.width)),211/height);
  if(zoom<.60)throw Error('Caption too dense near '+lines[0][0].text+'. Split the row.');
  let y=template.baseline+13-height*zoom;
  return rows.map(({run,width,ascent,descent})=>{
    y+=ascent*zoom;
    const result={run,x:540-width*zoom/2,y,zoom};
    y+=(descent+18)*zoom;
    return result;
  });
}

export function ReelCaptions({words,direction,template,seconds,motion='full'}:{
  words:readonly WordCaptionCue[];direction:ReelDirection;template:Template;seconds:number;
  motion?:'full'|'static';
}){
  const groups=React.useMemo(()=>planReel(words,direction,template.maxCharacters),[words,direction,template.maxCharacters]);
  const active=groups.find(g=>g.start<=seconds&&seconds<g.end);
  const rows=React.useMemo(()=>active?typeset(active.lines,template):[],[active,template]);
  if(!active)return null;
  return <svg viewBox="0 0 1080 1920" aria-label="Narration" data-caption="reel"
    style={{position:'absolute',inset:0,width:'100%',height:'100%',zIndex:100,pointerEvents:'none'}}>
    <g style={{filter:'drop-shadow(0 3px 4px #07191ccc)'}}>
      {rows.map(({run,x,y,zoom},i)=><g key={i} transform={`translate(${x} ${y}) scale(${zoom})`}>
        {run.map(({word:w,left,size,family,width},index)=>{
          const last=run[index+1]?.word;
          const lineEnd=!last || last.accentStart!==w.accentStart;
          const start=run.find(r=>r.word.index===w.accentStart)?.left??left;
          const span=width+left-start;
          const age=seconds-w.startSourceSeconds;
          if(age<0)return null;
          const p=motion==='full'?Math.min(1,age/.105):1;
          const enter=(1-p)**3;
          const accent=w.look!=='plain';
          const flourish=w.look==='flourish';
          const ink=w.look==='plain' ? template.color : (inks[w.look] ?? template.numberColor);
          const origin=w.look==='red'?-1:w.look==='green'?1:0;
          const scale=1-enter*(accent ? .12 : .035);
          return <g key={w.index} data-cue={w.index} opacity={1-enter*.36}
            transform={`translate(${left+width*(1-scale)/2+enter*origin*12} ${enter*(accent?9:4)}) scale(${scale})`}>
            <text fontFamily={family} fontSize={size} stroke={template.outline} strokeWidth={template.strokeWidth}
              strokeLinejoin="round" paintOrder="stroke fill" fill={ink}>{w.text}</text>
            {lineEnd&&(flourish||w.look==='rise')&&<path transform={`translate(${start-left} 0)`}
              d={`M2 21 Q${span*.52} 9 ${span-5} 15`}
              pathLength={1} strokeDasharray="1" strokeDashoffset={motion==='full'?Math.max(0,1-age/.19):0}
              strokeLinecap="round" fill="none" stroke={flourish?'#F6BA54':'#68D3AB'} strokeWidth={7}/>}
          </g>;
        })}
      </g>)}
    </g>
  </svg>;
}
