import type {EditorialGridTone} from './framework/motion/EditorialGrid';

const tones:readonly EditorialGridTone[]=['amber','ice-white','violet','teal','electric-blue','amber'];
/** The rear plane never restarts at a foreground cut. Tints blend over 1.8 seconds. */
export const m1BackgroundAt=(seconds:number,cues:readonly number[])=>{
 if(!Number.isFinite(seconds)||cues.length!==7||cues[0]!==0||cues.some((n,i)=>!Number.isFinite(n)||(i>0&&n<=cues[i-1])))throw new Error('Invalid background clock');
 const travel=Math.max(0,Math.min(1,seconds/cues[6]));
 for(let i=1;i<6;i++){
  const start=cues[i]-.9,end=cues[i]+.9;
  if(seconds>=start&&seconds<=end){
   const u=(seconds-start)/(end-start);
   return {tone:tones[i-1],nextTone:tones[i],dark:i===1,nextDark:false,mix:u*u*(3-2*u),travel};
  }
 }
 let i=0;while(i<5&&seconds>=cues[i+1])i++;
 return {tone:tones[i],dark:i===0,mix:0,travel};
};
