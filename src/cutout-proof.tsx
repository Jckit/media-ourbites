import React from 'react';
import {getInputProps, registerRoot, Still} from 'remotion';
import {DirectedCutout, type CutoutArt} from './framework/motion/DirectedCutout';
import {insertTrack} from './framework/motion/InsertTrack';

// One row per chosen asset. Inspect the same mask, rim and grade as the film
// without hiding a bad edge behind another layer or reducing to phone size.
const assets = Object.values(getInputProps<Record<string, CutoutArt>>());
const margin = 48;
const width = Math.ceil(Math.max(...assets.map(a => a.maxWidth))) + 2 * margin;
const rows = assets.map(art => {
  const height = art.maxWidth * art.crop[3] / art.crop[2];
  const x = (width - art.maxWidth) / 2;
  const track = insertTrack([0, 1].map(f => [f, x, margin, art.maxWidth, height] as const));
  return {plan: {art, track}, height: Math.ceil(height) + 2 * margin};
});

function Proof() {
  return <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr'}}>
    {rows.map(({plan, height}, index) =>
      ['#f5f5f5', '#141414'].map(background => (
        <div key={index + background} style={{position: 'relative', width, height, background, overflow: 'hidden'}}>
          <DirectedCutout plan={plan} frame={0}/>
        </div>
      ))
    )}
  </div>;
}

registerRoot(() => <Still id="Cutouts" component={Proof}
  width={2 * width} height={rows.reduce((total, row) => total + row.height, 0)}/>);
