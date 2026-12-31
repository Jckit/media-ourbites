import type {WordCaptionCue} from './word-captions';
import {validateWordCaptionTrack} from './word-captions';

export type ReelDirection = {
  /** Each group lists the start word of one or two rows. All indices are zero-based. */
  rows: number[][];
  /** Director-confirmed spans. Legacy directions have no protected units. */
  units?: {at:number; quote:string}[];
  accents: {at:number; quote:string; look:string; scale:number}[];
};
// Keys are stable direction tokens. The template supplies the base and gold inks.
export const inks = {
  plain:null, red:'#FFAB97', green:'#91E8CD', gold:null,
  flourish:null, money:'#91E8CD', rise:'#91E8CD',
} as const;
type Look=keyof typeof inks;
export type ReelWord = WordCaptionCue & {index:number; look:Look; scale:number; accentStart?:number};

export function planReel(words:readonly WordCaptionCue[], edit:ReelDirection, limit=24){
  validateWordCaptionTrack({words,timingBasis:'measured-word-alignment',
    sourceAudioDurationSeconds:Math.max(...words.map(w=>w.endSourceSeconds))});
  const result:ReelWord[]=words.map((w,index)=>({...w,index,look:'plain',scale:1}));
  const starts=edit.rows.flat();
  if(starts[0]!==0 || starts.some((n,i)=>!Number.isInteger(n)||n>=words.length||(i>0&&n<=starts[i-1])))
    throw Error('Caption rows must cover the measured transcript in order');
  const protectedBreaks=new Set<number>();
  for(const {at,quote} of edit.units??[]){
    const end=at+quote.split(' ').length;
    if(!Number.isInteger(at)||at<0||end-at<2||end>words.length||
      words.slice(at,end).map(w=>w.text).join(' ')!==quote)
      throw Error('Stale caption unit: '+quote);
    for(let i=at+1;i<end;i++)protectedBreaks.add(i);
  }
  if(starts.some(i=>protectedBreaks.has(i)))throw Error('Split caption unit');
  const used=new Set<number>();
  for(const {at,quote,look,scale} of edit.accents){
    const end=at+quote.split(' ').length;
    if(!Number.isInteger(at)||at<0||!quote.trim()||end>words.length||
      words.slice(at,end).map(w=>w.text).join(' ')!==quote||starts.some(x=>x>at&&x<end))
      throw Error('Stale or split caption accent: '+quote);
    if(protectedBreaks.has(at)||protectedBreaks.has(end))
      throw Error('Emphasize the complete caption unit around '+quote);
    if(!Object.hasOwn(inks,look)||!Number.isFinite(scale)||scale<.9||scale>1.4)
      throw Error('Invalid reel accent: '+quote);
    for(let i=at;i<end;i++){
      if(used.has(i))throw Error('Two treatments for one word');
      used.add(i);
      Object.assign(result[i],{look,scale,accentStart:at});
    }
  }
  return edit.rows.map((rows,i)=>{
    if(!rows.length||rows.length>2)throw Error('Use one or two caption rows');
    const end=edit.rows[i+1]?.[0]??words.length;
    const lines=rows.map((n,j)=>result.slice(n,rows[j+1]??end));
    for(const line of lines){
      if(line.map(w=>w.text).join(' ').length>limit)throw Error('Caption row too long at '+line[0].index);
    }
    for(let k=rows[0]+1;k<end;k++){
      if(words[k].startSourceSeconds-words[k-1].endSourceSeconds>.35)
        throw Error('Split caption at pause before '+words[k].text);
    }
    return {lines, start:words[rows[0]].startSourceSeconds,
      end:Math.min(words[end-1].endSourceSeconds+.22,words[end]?.startSourceSeconds??Infinity)};
  });
}
