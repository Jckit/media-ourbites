const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {execFileSync} = require('node:child_process');
const {transformSync} = require('esbuild');
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');
const remotion = require('remotion');

function loadTsx(source, filename, overrides = {}) {
  const module = {exports: {}};
  const code = transformSync(source, {loader: 'tsx', format: 'cjs', jsx: 'automatic'}).code;
  vm.runInNewContext(code, {
    module, exports: module.exports,
    require: name => name in overrides ? overrides[name] : require(name),
  }, {filename});
  return module.exports;
}

const hostFile = 'src/OurbitesHost.tsx';
const previous = execFileSync('git', ['show', '8bcbebe:'+hostFile], {encoding:'utf8'});
const hookMock = {...remotion, useCurrentFrame:()=>0};
const layout = loadTsx(fs.readFileSync('src/framework/captions/caption-layout.ts','utf8'),'caption-layout.ts');
const sceneKit = loadTsx(fs.readFileSync('src/framework/scene-kit.tsx','utf8'),'scene-kit.tsx');
const observerApi = loadTsx(fs.readFileSync('src/framework/characters/concept-c-observer.ts','utf8'),'concept-c-observer.ts');
const m1Acting = loadTsx(fs.readFileSync('src/m1-observer.ts','utf8'),'m1-observer.ts',{
  './framework/characters/concept-c-observer':observerApi,
});
const oldHost = loadTsx(previous, hostFile, {remotion:hookMock}).OurbitesHost;
const newHost = loadTsx(fs.readFileSync(hostFile,'utf8'), hostFile, {remotion:hookMock}).OurbitesHost;
for (const pose of ['neutral','explain','think','point','react']) {
  for (const props of [{pose}, {pose,poseFrom:'react',poseBlend:.4}]) {
    assert.equal(renderToStaticMarkup(React.createElement(newHost,props)),
      renderToStaticMarkup(React.createElement(oldHost,props)), 'Default host changed');
  }
}

const backgroundApi=loadTsx(fs.readFileSync('src/m1-background.ts','utf8'),'m1-background.ts');
const {m1PressPose, m1FilmShotAt, M1_REVIEW_CUES, m1ChargeApproach, m1PressFraming, m1PressInputPose, m1FinancingPose} = loadTsx(fs.readFileSync('src/M1AnthropicFilm.tsx','utf8'),
  'M1AnthropicFilm.tsx', {
    './OurbitesHost': {OurbitesHost:newHost},
    '../episodes/002/m1-episode.json': require('../episodes/002/m1-episode.json'),
    './framework/captions/WordCaptionOverlay': {WordCaptionOverlay:()=>null},
    './framework/captions/caption-layout': layout,
    './framework/motion/EditorialGrid': {EditorialGrid:()=>null},
    './framework/motion/EditorialMediaFrame': {EditorialMediaFrame:()=>null},
    './framework/scene-kit': sceneKit,
    './framework/characters/OurbitesHostConceptC':{OurbitesHostConceptC:()=>null},
    './framework/characters/concept-c-observer':observerApi,
    './m1-observer':m1Acting,
    './m1-background':backgroundApi,
  });
const previousScene = execFileSync('git', ['show','0a8099e:src/M1AnthropicFilm.tsx'], {encoding:'utf8'});
const previousPose = loadTsx(previousScene, 'previous-M1AnthropicFilm.tsx', {
  './OurbitesHost': {OurbitesHost:newHost},
  '../episodes/002/m1-episode.json': require('../episodes/002/m1-episode.json'),
}).m1PressPose;
for (let frame=0;frame<300;frame++) {
  const {hand, ...previousGraphics} = previousPose(frame/30);
  assert.equal(JSON.stringify(m1PressPose(frame/30)), JSON.stringify(previousGraphics),
    'Approved ledger/graphics choreography changed at frame '+frame);
}
const before = m1PressPose(3.4-1e-6).sheet;
const after = m1PressPose(3.4+1e-6).sheet;
assert.ok(Math.hypot(before.x-after.x,before.y-after.y)<.01, 'Sheet jumps on release');
for (let i=102;i<174;i++) {
  const a=m1PressPose(i/30).sheet;
  const b=m1PressPose((i+1)/30).sheet;
  assert.ok(b.y<=a.y+.01, 'Sheet reverses away from the ledger');
  assert.ok(Math.hypot(b.x-a.x,b.y-a.y)<55, 'Excessive adjacent-frame travel');
}
for (const t of [5.8,7,9.9]) {
  const s=m1PressPose(t).sheet;
  assert.equal(s.x,730);
  assert.equal(s.y,740);
  assert.ok(Math.abs(s.scale-.82)<1e-10);
}
console.log('Passed host parity, all-frame graphics parity, sheet continuity and settled landing checks.');

// Every review frame belongs to exactly one shot; boundary frames enter the next
// shot without a duplicate frame or a gap. These are provisional scene cues.
const counts = Array(6).fill(0);
for (let frame=0; frame<1011; frame++) {
  const shot = m1FilmShotAt(frame/30);
  counts[shot.index]++;
  assert.ok(shot.seconds >= 0 && shot.seconds < shot.duration + 1e-8);
}
assert.ok(counts.every(count=>count>0));
for (let i=1; i<6; i++) {
  assert.equal(m1FilmShotAt(M1_REVIEW_CUES[i]-1e-8).index, i-1);
  assert.equal(m1FilmShotAt(M1_REVIEW_CUES[i]).index, i);
}
assert.equal(m1FilmShotAt(40).index,5);
assert.throws(()=>m1FilmShotAt(0,[0,1,1,3,4,5,6]),/increasing/);
assert.throws(()=>m1FilmShotAt(0,[0,1,2]),/seven/);
console.log('Passed all-frame six-shot coverage and cue-boundary checks: '+counts.join(', '));

const cueWords = 'Anthropic reported a hundred and four billion dollars. Compute and infrastructure are expensive.'.split(' ')
  .map((text,i)=>({text,startSourceSeconds:i/4,endSourceSeconds:(i+1)/4,lineId:'old'}));
const grouped = layout.groupCaptionWords(cueWords);
assert.deepEqual(grouped.map(w=>[w.text,w.startSourceSeconds,w.endSourceSeconds]),
  cueWords.map(w=>[w.text,w.startSourceSeconds,w.endSourceSeconds]));
for (const line of new Set(grouped.map(w=>w.lineId))) {
  assert.ok(grouped.filter(w=>w.lineId===line).map(w=>w.text).join(' ').length<=24);
}
assert.equal(layout.OURBITES_CAPTION_LAYOUT.maxWidth,864);
assert.equal(layout.OURBITES_CAPTION_LAYOUT.fontSize,80);
console.log('Passed 24-character caption grouping with unchanged measured times and text.');
const candidateCues=[0,5.5,10.68,16.72,22.38,28.98,36.75];
for (let frame=0;frame<Math.ceil(candidateCues[6]*30);frame++) {
  const shot=m1FilmShotAt(frame/30,candidateCues);
  assert.ok(shot.seconds>=0 && shot.seconds<shot.duration);
}
const longWord={text:'anexceptionallylongunbrokentechnicalword',startSourceSeconds:0,endSourceSeconds:1,lineId:'one'};
assert.equal(layout.groupCaptionWords([longWord])[0].text,longWord.text);
const currency=[{...longWord,text:'$94.32B'},{...longWord,text:'charge',startSourceSeconds:1,endSourceSeconds:2}];
assert.equal(layout.groupCaptionWords(currency).map(w=>w.text).join(' '),'$94.32B charge');
console.log('Passed extended review clock and unbroken number/long-word checks.');
for (const clock of [M1_REVIEW_CUES,candidateCues]) {
  const performance=m1Acting.m1ObserverPerformance(clock);
  for(let f=0;f<Math.ceil(clock[6]*30);f++) {
    const pose=observerApi.observerAt(f/30,performance);
    for (const key of ['gazeX','gazeY','headTilt','expressionMix','blink']) assert.ok(Number.isFinite(pose[key]));
    assert.ok(pose.blink>=0&&pose.blink<=1);
    assert.ok(Math.abs(pose.headTilt)<=5);
  }
}
assert.equal(m1Acting.m1ObserverLayout.width,560);
assert.equal(m1Acting.m1ObserverLayout.top+390*560/360,1920);
assert.ok(m1Acting.m1ObserverLayout.captionTop+184<m1Acting.m1ObserverLayout.top+60*560/360);
assert.throws(()=>m1Acting.m1ObserverPerformance([0,2,1]),/Invalid/);
console.log('Passed M1-owned observer clocks, 560px torso crop and caption/head spacing.');
const charge=m1ChargeApproach(5.5), camera=m1PressFraming(0), entry=m1PressInputPose(0);
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-8,`Handoff mismatch ${a} vs ${b}`);
close(540+(charge.x-540)*1.08,540+(entry.x+camera.x-540)*camera.zoom);
close(540+(charge.y-800)*1.08,780+(entry.y+camera.y-780)*camera.zoom-300);
close(charge.scale*1.08,entry.scale*camera.zoom);
close(charge.angle,entry.angle);
console.log('Passed camera-aware charge-card position, footprint and rotation match at the press cut.');

// Optical weight is opt-in: the shared reference art and other episodes retain exact markup.
const rigApi=loadTsx(fs.readFileSync('src/framework/characters/ConceptCPointRig.ts','utf8'),'ConceptCPointRig.ts');
const hostOverrides={'./ConceptCPointRig':rigApi,'./concept-c-observer':observerApi};
const cPath='src/framework/characters/OurbitesHostConceptC.tsx';
const oldC=loadTsx(execFileSync('git',['show','69d7cb6:'+cPath],{encoding:'utf8'}),'old-C.tsx',hostOverrides).OurbitesHostConceptC;
const newC=loadTsx(fs.readFileSync(cPath,'utf8'),'new-C.tsx',hostOverrides).OurbitesHostConceptC;
for(const pose of ['neutral','explain','think','point','react']) {
 for(const extra of [{},{expression:'concerned',blink:.3,headTilt:-2}]) {
  const props={pose,...extra};
  assert.equal(renderToStaticMarkup(React.createElement(oldC,props)),renderToStaticMarkup(React.createElement(newC,props)));
 }
}
const lightFace=renderToStaticMarkup(React.createElement(newC,{faceStrokeScale:.62}));
assert.ok(lightFace.includes('stroke-width="4.34"'));
console.log('Passed unchanged default Concept C markup across poses and opt-in lighter facial outline.');

const wordApi=loadTsx(fs.readFileSync('src/framework/captions/word-captions.ts','utf8'),'word-captions.ts');
const captions=loadTsx(fs.readFileSync('src/framework/captions/WordCaptionOverlay.tsx','utf8'),'WordCaptionOverlay.tsx',{
 './word-captions':wordApi,'./caption-layout':layout,
}).WordCaptionOverlay;
const track={words:[{text:'clear',startSourceSeconds:0,endSourceSeconds:1,lineId:'one'}]};
const dark=renderToStaticMarkup(React.createElement(captions,{track,sourceTimeSeconds:.5,tone:'dark'}));
const light=renderToStaticMarkup(React.createElement(captions,{track,sourceTimeSeconds:.5}));
assert.ok(dark.includes('color:#FFFEF9'));
assert.ok(light.includes('color:#142B38'));
assert.equal(dark.includes('clear'),light.includes('clear'));
console.log('Passed readable dark-opening caption theme with unchanged words and light default.');

const financing=m1FinancingPose(5.18,5.18), next=m1ChargeApproach(0);
for(const key of ['x','y','scale','angle'])close(financing[key],next[key]);
for(let f=0;f<1103;f++) {
 const body=m1Acting.m1BodyAt(f/30,candidateCues);
 assert.ok(body.poseMix>=0&&body.poseMix<=1);
 assert.ok(['neutral','think','react','explain'].includes(body.pose));
}
const poseMarkup=renderToStaticMarkup(React.createElement(newC,{pose:'think',poseFrom:'neutral',poseMix:.5,expression:'neutral'}));
assert.ok(!poseMarkup.includes('NaN'));
assert.notEqual(poseMarkup,renderToStaticMarkup(React.createElement(newC,{pose:'think',expression:'neutral'})));
console.log('Passed financing-card match cut and bounded articulated observer poses across the complete clock.');

for(let f=0;f<1103;f++){
 const bg=backgroundApi.m1BackgroundAt(f/30,candidateCues);
 assert.ok(bg.mix>=0&&bg.mix<=1&&bg.travel>=0&&bg.travel<=1);
}
for(const cue of candidateCues.slice(1,6)){
 const a=backgroundApi.m1BackgroundAt(cue-1e-5,candidateCues),b=backgroundApi.m1BackgroundAt(cue+1e-5,candidateCues);
 assert.equal(a.tone,b.tone);assert.equal(a.nextTone,b.nextTone);
 assert.ok(Math.abs(a.mix-b.mix)<.0001);
 assert.ok(Math.abs(a.travel-b.travel)<.0001);
 close(backgroundApi.m1BackgroundAt(cue,candidateCues).mix,.5);
}
assert.throws(()=>backgroundApi.m1BackgroundAt(0,[0,1,1]),/Invalid/);
console.log('Passed persistent rear-plane clock and smooth tint blends through every foreground cut.');
