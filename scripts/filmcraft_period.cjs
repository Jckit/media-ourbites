// Optional layers for period material. The screen stays open for native footage.
const {chromium}=require('playwright');
const [label='', cols='1', rows='1']=process.argv.slice(2);
const columns=Number(cols),lines=Number(rows);
if (![columns,lines].every(n=>Number.isInteger(n)&&n>=1&&n<=40)) throw Error('Use 1 to 40 columns and rows');
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try {
 const page=await browser.newPage();
 for (const [name,w,h] of [['Receiver',1040,790],['Print',504,638],['Units',columns*50,lines*62]]) {
 const url=await page.evaluate(([name,w,h,label,columns,lines])=>{
   const el=document.createElement('canvas');el.width=w*2;el.height=h*2;
   const c=el.getContext('2d');c.scale(2,2);
   function rect(x,y,a,b,r,color){c.beginPath();c.roundRect(x,y,a,b,r);c.fillStyle=color;c.fill()}
   function gradient(...colors){const g=c.createLinearGradient(0,0,0,h);colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v));return g}
   function disc(x,y,r,color){c.fillStyle=color;c.beginPath();c.arc(x,y,r,0,2*Math.PI);c.fill()}
   let seed=71;
   function grain(strength){
     const pixels=c.getImageData(0,0,w*2,h*2);
     for(let i=0;i<pixels.data.length;i+=4){
       seed=seed*16807%2147483647;
       const n=(seed/2147483647-.5)*strength;
       for(let ch=0;ch<3;ch++) pixels.data[i+ch]+=n;
     }
     c.putImageData(pixels,0,0)
   }
   if(name==='Receiver'){
     const brass=gradient('#8e7042','#ffe0ac','#977649','#dbc194','#735438');
     c.shadowColor='#030504bc';c.shadowBlur=28;c.shadowOffsetY=14;
     rect(15,18,1010,738,58,'#100d0b');c.shadowColor='transparent';
     rect(16,12,1008,734,60,gradient('#e1b580','#895130','#472719','#6c4022','#25150e'));
     for(let i=0;i<237;i++)rect(36,33+i*2.9,967,1,1,'#240f062d');
     rect(36,34,968,684,39,brass);rect(40,38,960,676,35,gradient('#3d3128','#181818','#29221e'));
     rect(52,52,846,644,95,brass);rect(57,57,836,634,92,'#100e0c');
     c.globalCompositeOperation='destination-out';rect(76,76,798,596,82,'black');c.globalCompositeOperation='source-over';
     rect(76,76,798,596,82,gradient('#fff9dc58','#fffbe900','#281e1000','#0b0c0f74'));
     for(let i=0;i<2;i++){
       const y=118+131*i;
       disc(947,y,49,'#0e0a07');disc(947,y,45,brass);disc(947,y,40,'#221e1a');
       c.save();c.translate(947,y);c.rotate(i?.56:-.7);
       for(let j=0;j<20;j++){rect(-1,-36,2,6,0,'#cab698');c.rotate(Math.PI/10)}
       rect(-11,-31,22,62,7,'#090704');rect(-10,-32,19,58,5,'#625347');rect(-6,-31,10,16,2,'#efe5c8');c.restore()
     }
     for(let y=333;y<653;y+=10)rect(915,y,66,5,2,'#0a0807');
     disc(948,682,7,'#f3994b');grain(17)
   }else if(name==='Print'){
     rect(0,0,w,h,4,'#fff5dc');grain(21);
     c.fillStyle='#594837';c.font='italic 31px Georgia';c.textAlign='center';c.fillText(label,252,612)
   }else{
     // Each cell corresponds to one complete unit of the stated comparison.
     for(let col=0;col<columns;col++)for(let row=0;row<lines;row++)
       rect(col*50+3,row*62+4,44,54,6,(col===0&&row===0)?'#fff6de':'#f9ba56')
   }
   return el.toDataURL('image/png').split(',')[1];
 },[name,w,h,label,columns,lines]);
 require('fs').writeFileSync('Native/Artwork/'+name+'.png',Buffer.from(url,'base64'),{flag:'wx'});
 }
 }finally{await browser.close()}
})()
