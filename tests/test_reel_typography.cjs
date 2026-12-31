// Check the shared SVG renderer with synthetic text, independent of installed fonts.
const assert = require('node:assert/strict');
const {buildSync} = require('esbuild');
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');
const template = require('../styles/captions.json');
const bundle = buildSync({
  entryPoints: ['src/framework/captions/ReelCaptions.tsx'],
  bundle: true, platform: 'node', packages: 'external', write: false,
});
const mod = {exports: {}};
const measured = [];
const documentStub = {
  createElement: () => ({getContext: () => ({
    measureText(text) {
      measured.push([this.font, text]);
      return {width: 200, actualBoundingBoxLeft: 0, actualBoundingBoxRight: 200,
        actualBoundingBoxAscent: 75, actualBoundingBoxDescent: 15};
    },
  })}),
};
new Function('module', 'require', 'document', bundle.outputFiles[0].text)(mod, require, documentStub);
const words = ['Profit', 'rose'].map((text, i) => ({
  text, lineId: 'sample', startSourceSeconds: i * .5, endSourceSeconds: i * .5 + .4,
}));
function frame(seconds, look, theme = template) {
  const direction = {rows: [[0]], accents: [{at: 1, quote: 'rose', look, scale: 1.15}]};
  return renderToStaticMarkup(React.createElement(mod.exports.ReelCaptions,
    {words, direction, template: theme, seconds}));
}
for (const look of ['plain', 'red', 'green', 'gold', 'rise', 'flourish', 'money']) {
  assert.doesNotMatch(frame(.49, look), />rose</);
  const start = frame(.5, look);
  const held = frame(.8, look);
  assert.notEqual(start, held);
  assert.match(held, />Profit<\/text>/);
  assert.match(held, />rose<\/text>/);
  assert.equal(held.split(template.fontFile).length - 1, 2);
  assert.equal(held.split('stroke="' + template.outline + '"').length - 1, 2);
  assert.equal(held.split('stroke-width="' + template.strokeWidth + '"').length - 1, 2);
  if (look === 'flourish' || look === 'rise') {
    assert.match(start, /stroke-dashoffset="1"/);
    assert.match(held, /stroke-dashoffset="0"/);
  }
}
assert(measured.every(([font, text]) => font.includes(template.fontFile) && ['Profit', 'rose'].includes(text)));
const custom = frame(.8, 'flourish', {...template, fontFile: 'ChannelTest.ttf'});
assert.equal(custom.split('ChannelTest.ttf').length - 1, 2);
console.log('PASS: shared lettering, transcript case, cue timing and motion in seven treatments');

const named = words.map((w,i)=>({...w,text:['Maya','Li'][i]}));
const unit={at:0,quote:'Maya Li'};
const phrase=(seconds, accent, rows=[[0]])=>renderToStaticMarkup(React.createElement(
  mod.exports.ReelCaptions,{words:named,template,seconds,direction:{
    rows,units:[unit],accents:[{...accent,scale:1.1,look:'flourish'}]}}));
assert.doesNotMatch(phrase(.3,unit),/>Li<|<path/);
assert.equal((phrase(.8,unit).match(/<path/g)||[]).length,1);
assert.equal((phrase(.8,unit).match(/fill="#FFCF79"/g)||[]).length,2);
assert.throws(()=>phrase(.8,{at:1,quote:'Li'}),/complete caption unit/);
assert.throws(()=>phrase(.8,unit,[[0,1]]),/Split caption unit/);
console.log('PASS: whole-name treatment, single stroke, separate word timing');
