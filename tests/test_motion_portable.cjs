// Exercise the shared APIs without an episode, a recorded voice or image files.
const assert = require('node:assert/strict');
const {buildSync} = require('esbuild');
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');

const names = ['ArchiveLine', 'DocumentDesk', 'EditorialGrid', 'EditorialStage',
  'EnvironmentStage', 'InsertTrack', 'PictureBridge', 'SpokenLayers'];
const {outputFiles} = buildSync({
  stdin: {
    contents: names.map(name => 'export * from "./src/framework/motion/' + name + '";').join('\n'),
    resolveDir: process.cwd(),
  },
  bundle: true, platform: 'node', format: 'cjs', packages: 'external', write: false,
});
const api = {exports: {}};
new Function('module', 'exports', 'require', outputFiles[0].text)(api, api.exports, require);
const {spokenLayers, insertTrack, focusTransform, move, gridOffset, environmentHandoff,
  planBridges, ArchiveLine, DocumentDesk, PhotoMatte} = api.exports;

const cues = ['first', 'second', 'last'].map((text, i) => ({
  text, lineId: 'demo', startSourceSeconds: 1.01 + i, endSourceSeconds: 1.5 + i,
}));
const {frame, layer} = spokenLayers(cues, 30);
assert.equal(frame(['demo', 'first']), 31);
assert.equal(frame(['demo', 'second', -2]), 59);
assert.throws(() => frame(['demo', 'absent']), /missing/);
assert.throws(() => frame(['demo', 'first', -32]), /Invalid/);
assert.throws(() => spokenLayers([...cues, cues[0]], 30).frame(['demo', 'first']), /Ambiguous/);
const keys = [
  [['demo', 'first'], 0, 0, 100, 50, 1, 0, t => t * t],
  [['demo', 'second'], 100, 0, 100, 50],
  [['demo', 'last'], 100, 0, 100, 50],
];
const subject = layer(keys);
const detail = insertTrack([[51, 10, 0, 10, 10], [71, 20, 0, 10, 10]]);
assert.equal(subject(30), null);
assert.equal(subject(46).x, 25);
assert.equal(subject(61).x, 100);
assert.ok(detail(61));
assert.equal(detail(71), null);
assert.ok(subject(71));
assert.equal(subject(91), null);
assert.throws(() => layer([keys[0], keys[0]]), /Invalid/);
const shifted = cues.map(w => ({...w, startSourceSeconds: w.startSourceSeconds + 1,
  endSourceSeconds: w.endSourceSeconds + 1}));
assert.deepEqual(spokenLayers(shifted, 30).layer(keys)(76), subject(46));

assert.equal(move(-1, 0, 10), 0);
assert.equal(move(11, 0, 10), 1);
assert.throws(() => focusTransform([0, 0], 0), /positive/);
const position = gridOffset(1);
assert.notDeepEqual(gridOffset(2), position);
assert.deepEqual(gridOffset(1), position);
const bridge = {to: 'b', before: 4, after: 6, reason: 'hold one object', mode: 'mix'};
const [window] = planBridges({a: 0, b: 30}, [bridge], 60);
assert.deepEqual([window.start, window.end], [26, 36]);
assert.throws(() => planBridges({a: 0, b: 30}, [bridge, bridge], 60), /overlap/);
assert.ok(environmentHandoff(29, 30, 5, 5).blend < 0.5);
assert.ok(environmentHandoff(30, 30, 5, 5).blend > 0.5);
assert.throws(() => ArchiveLine({region: [7, 0, 5, 3], width: 10, sourceWidth: 10,
  highlight: [0, 1], progress: 0, src: ''}), /crop/);
assert.throws(() => PhotoMatte({size: [1, 1], path: ' ', src: ''}), /matte/);
const desk = React.createElement('svg', null, React.createElement(DocumentDesk, {seconds: 1}));
assert.match(renderToStaticMarkup(desk), /desk-grain/);
console.log('Portable motion checks passed with synthetic fixtures.');
