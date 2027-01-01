// Compile the actual channel text component to a transparent video, one timed edit per phrase.
// Also export conventional text and timing for FilmCraft's live graphics track.
const {chromium}=require('playwright');
const {buildSync}=require('esbuild');
const {spawn}=require('node:child_process');
const {once}=require('node:events');
const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..'),work=path.resolve(process.argv[2]||'.');
const read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const clock=read(path.join(work,'clock.json')), pages=read(path.join(work,'captions.json'));
const template=read(path.join(root,'styles/captions.json'));
const font=fs.readFileSync(path.join(root,'public/ourbites-fonts',template.fontFile));
if(require('node:crypto').createHash('sha256').update(font).digest('hex')!==template.fontSha256)throw Error('Different caption font');
const bundle=buildSync({stdin:{resolveDir:root,loader:'tsx',contents:`
import React from 'react';import {createRoot} from 'react-dom/client';import {flushSync} from 'react-dom';
import {ReelCaptions} from './src/framework/captions/ReelCaptions';
import {planReel} from './src/framework/captions/reel-direction';
window.load=async({clock,direction,template,font})=>{
 const face=new FontFace(template.fontFile,'url("data:font/ttf;base64,'+font+'")');
 document.fonts.add(face);await face.load();
 const plan=planReel(clock.words,direction,template.maxCharacters);
 const root=createRoot(document.querySelector('main'));
 let last='';
 window.draw=f=>{
  const seconds=f/clock.fps;
  flushSync(()=>root.render(<ReelCaptions words={clock.words} direction={direction} template={template} seconds={seconds}/>));
  const svg=document.querySelector('main svg');
  const group=plan.find(g=>g.start<=seconds&&seconds<g.end);
  const words=group?.lines.flat().filter(w=>w.startSourceSeconds<=seconds)??[];
  const items=[...document.querySelectorAll('[data-cue]')];
  if(words.length!==items.length)throw Error('Lost caption at '+f);
  items.forEach((g,i)=>{
    const box=g.getBoundingClientRect();
    if(g.textContent!==words[i].text||box.x<108||box.right>972||box.top<1||box.bottom>=356)throw Error('Caption bounds or clock at '+f);
  });
  const html=svg?.outerHTML||'blank',changed=html!==last;
  last=html;return changed;
 };
 return plan.map(({lines,start,end})=>({start:Math.ceil(start*clock.fps-1e-6),stop:Math.ceil(end*clock.fps-1e-6),
   rows:lines.map(row=>row.map(w=>w.text).join(' ')),words:lines.flat().map(w=>({index:w.index,frame:Math.ceil(w.startSourceSeconds*clock.fps-1e-6)}))}));
};`},write:false,bundle:true,platform:'browser',define:{'process.env.NODE_ENV':'"production"'}}).outputFiles[0].text;
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const out=path.join(work,'Edit','Type');fs.mkdirSync(out,{recursive:true});
 let enc;
 try{
 const page=await browser.newPage({viewport:{width:1080,height:360}});
 await page.setContent('<style>body{margin:0;overflow:hidden}main{position:absolute;top:-1340px;left:0;width:1080px;height:1920px}</style><main></main>');
 await page.addScriptTag({content:bundle});
 const groups=await page.evaluate(a=>window.load(a),{clock,direction:pages[0].direction,template,font:font.toString('base64')});
 enc=spawn(process.env.FFMPEG||'ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(clock.fps),'-i','pipe:0','-c:v','prores_ks','-threads','3','-profile:v','4','-pix_fmt','yuva444p10le','-alpha_bits','16','-vendor','apl0',path.join(out,'Barlow.mov')],{stdio:['pipe','inherit','inherit']});
 const done=once(enc,'exit');let buffer;
 for(let f=0;f<clock.frames;f++){
   const changed=await page.evaluate(f=>window.draw(f),f);
   if(changed||!buffer)buffer=await page.screenshot({omitBackground:true});
   if(!enc.stdin.write(buffer))await once(enc.stdin,'drain');
 }
 enc.stdin.end();if((await done)[0])throw Error('Caption encode failed');
 fs.writeFileSync(path.join(work,'phrases.json'),JSON.stringify(groups,null,2));
 console.log(clock.frames,groups.length,clock.words.length);
 }finally{if(enc&&enc.exitCode===null)enc.kill();await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
