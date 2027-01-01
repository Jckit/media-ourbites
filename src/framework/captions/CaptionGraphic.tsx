/// <reference lib="dom.iterable" />
import type {Caption} from '@remotion/captions';
import React from 'react';
import {cancelRender,continueRender,delayRender,staticFile} from 'remotion';
import type {WordCaptionCue} from './word-captions';

import {ReelCaptions} from './ReelCaptions';
import type {ReelDirection} from './reel-direction';

type Page = Caption & {direction?:ReelDirection; first:number; count:number; width:number};
type Template = {
  fontFile:string; fontSize:number; maxWidth:number; maxCharacters:number; baseline:number;
  color:string; numberColor:string; outline:string; strokeWidth:number;
};

const loaded = new Map<string,Promise<FontFace>>();
function ensureFont(file:string) {
  if (typeof document === 'undefined' || loaded.has(file)) return;
  const handle=delayRender('Load measured caption font');
  const face=new FontFace(file, `url("${staticFile('ourbites-fonts/'+file)}")`);
  document.fonts.add(face);
  loaded.set(file,face.load());
  face.loaded.then(()=>continueRender(handle)).catch(cancelRender);
}

// Keep the entire line in the typesetter. Only ink is revealed on each onset.
// The input words remain the sole timing source for spoken names and figures.
export function CaptionGraphic({words,pages,template,seconds}:{
  words:readonly WordCaptionCue[]; pages:readonly Page[]; template:Template; seconds:number;
}) {
  ensureFont(template.fontFile);
  const direction=pages[0]?.direction;
  if(direction){
    if(pages.map(page=>page.text).join(' ')!==words.map(w=>w.text).join(' '))
      throw Error('Rebuild directed captions for the current transcript');
    return <LoadedReel words={words} direction={direction} template={template} seconds={seconds}/>;
  }
  const page=pages.find(p=>words[p.first].startSourceSeconds<=seconds && seconds*1000<p.endMs);
  if (!page) return null;
  const line=words.slice(page.first,page.first+page.count);
  if (line.map(w=>w.text).join(' ')!==page.text || page.width>template.maxWidth ||
      page.text.length>template.maxCharacters) throw new Error('Rebuild captions for this clock and template');
  return <svg viewBox="0 0 1080 1920" style={{position:'absolute',inset:0,width:'100%',height:'100%',
    pointerEvents:'none',zIndex:100}} aria-label="Narration">
    <text x={540} y={template.baseline} textAnchor="middle" fontFamily={`"${template.fontFile}"`}
      fontSize={template.fontSize} stroke={template.outline} strokeWidth={template.strokeWidth}
      strokeLinejoin="round" paintOrder="stroke fill" xmlSpace="preserve"
      textLength={page.width-2*template.strokeWidth} lengthAdjust="spacingAndGlyphs">
      {line.map((word,i)=><tspan key={page.first+i}
        opacity={seconds>=word.startSourceSeconds?1:0}
        fill={/\d/.test(word.text)?template.numberColor:template.color}>
        {(i?' ':'')+word.text}
      </tspan>)}
    </text>
  </svg>;
}

// A pre-font canvas measurement stays cached for the entire phrase. Mount only once ready.
function LoadedReel(props:React.ComponentProps<typeof ReelCaptions>){
  const [ready,setReady]=React.useState(false);
  const [handle]=React.useState(()=>delayRender('Typeset directed captions'));
  React.useEffect(()=>{
    let live=true;
    loaded.get(props.template.fontFile)!.then(()=>{if(live)setReady(true)}).catch(cancelRender);
    return ()=>{live=false};
  },[props.template.fontFile]);
  React.useEffect(()=>{if(ready)continueRender(handle)},[ready,handle]);
  return ready?<ReelCaptions {...props}/>:null;
}
