"""Author original review sounds and mix them locally against an episode clock.

No reference recordings or third-party samples are used to author the music/SFX.
Narration, ducked stems and hash-bound mix receipts stay in ignored out/.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RATE = 48000


def db(value):
    return 20 * math.log10(max(float(value), 1e-12))


def write_wav(path, samples):
    if path.exists():
        raise ValueError(f"Refusing to overwrite {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    samples = np.asarray(samples)
    channels = 1 if samples.ndim == 1 else samples.shape[1]
    with wave.open(str(path), "wb") as writer:
        writer.setparams((channels, 2, RATE, 0, "NONE", "not compressed"))
        writer.writeframes((np.clip(samples, -.999, .999) * 32767).astype('<i2').tobytes())


def read_asset(path):
    with wave.open(str(path), "rb") as reader:
        if reader.getframerate() != RATE or reader.getsampwidth() != 2:
            raise ValueError("Sound assets must be 48kHz PCM16")
        channels = reader.getnchannels()
        if channels not in (1, 2):
            raise ValueError('Sound assets must be mono or stereo')
        audio = np.frombuffer(reader.readframes(reader.getnframes()), dtype='<i2').astype(float) / 32768
    audio = audio.reshape(-1, channels)
    return np.repeat(audio, 2, axis=1) if channels == 1 else audio


def make_assets(directory):
    """A sparse eight-bar cue and six purpose-specific sounds, not a sample library."""
    directory.mkdir(parents=True, exist_ok=True)
    beat = 60 / 88
    count = round(32 * beat * RATE)
    bed = np.zeros((count, 2))
    chords = [(48, 51, 55, 62), (44, 48, 51, 55), (51, 55, 58, 65), (46, 50, 53, 60)]
    frequency = lambda midi: 440 * 2 ** ((midi - 69) / 12)
    for bar, chord in enumerate(chords):
        start = round(bar * 8 * beat * RATE)
        length = min(count - start, round(8 * beat * RATE))
        t = np.arange(length) / RATE
        envelope = np.minimum(t / .45, 1) * np.minimum((length / RATE - t) / .65, 1)
        for side, detune in enumerate((.999, 1.001)):
            pad = sum(np.sin(2 * np.pi * frequency(note) * detune * t) for note in chord) / 4
            bass = np.sin(2 * np.pi * frequency(chord[0] - 12) * t)
            bed[start:start + length, side] += envelope * (.13 * pad + .035 * bass)
        for j, note in enumerate((chord[2] + 12, chord[1] + 12, chord[3], chord[2] + 12)):
            at = start + round((j * 2 + .5) * beat * RATE)
            length = min(round(.9 * RATE), count - at)
            t = np.arange(length) / RATE
            env = np.minimum(t / .008, 1) * np.exp(-t * 6)
            pluck = env * (np.sin(2 * np.pi * frequency(note) * t) + .13 * np.sin(4 * np.pi * frequency(note) * t))
            bed[at:at + length, j % 2] += .11 * pluck
            bed[at:at + length, 1 - j % 2] += .07 * pluck
    bed *= .7 / max(np.max(np.abs(bed)), 1e-9)
    sounds = {"curious-bed.wav": bed}
    rng = np.random.default_rng(20261201)
    for name, duration in (("paper-lift", .48), ("paper-turn", .42), ("press", .19),
                           ("ledger-land", .22), ("value-mark", .18), ("server-start", .8)):
        t = np.arange(round(duration * RATE)) / RATE
        noise = rng.normal(0, 1, len(t))
        if name.startswith('paper'):
            grain = np.convolve(noise, np.ones(7) / 7, mode='same')
            sound = grain * np.sin(np.pi * t / duration) ** 2
        elif name == 'server-start':
            grain = np.convolve(noise, np.ones(90) / 90, mode='same')
            sound = (.6 * grain + .04 * np.sin(2 * np.pi * 140 * t)) * np.sin(np.pi * t / duration) ** 2
        elif name == 'value-mark':
            sound = np.sin(2 * np.pi * 740 * t) * np.exp(-t * 30)
        else:
            pitch = 145 if name == 'press' else 210
            sound = (np.sin(2 * np.pi * pitch * t) + .25 * noise) * np.exp(-t * 35)
        sound *= np.minimum(t / .003, 1)
        sound *= np.minimum((duration - t) / .012, 1)
        sounds[name + '.wav'] = sound * (.7 / max(np.max(np.abs(sound)), 1e-9))
    manifest = {"status": "original-procedural-review-candidate", "external_samples": [],
                "description": "Sparse 88 BPM original eight-bar cue, sine-based pads/plucks; seeded original noise/tone SFX.",
                "release_approval": "Owner listening and final-media approval remain required", "assets": {}}
    for name, sound in sounds.items():
        path = directory / name
        write_wav(path, sound)
        manifest['assets'][name] = hashlib.sha256(path.read_bytes()).hexdigest()
    (directory / 'provenance.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(f"Authored {len(sounds)} non-voice audio assets")


def duck_envelope(narration, block_frames=960):
    """20ms RMS gate, 40ms lookahead, fast attack and 250ms release."""
    mono = narration.mean(axis=1)
    blocks = math.ceil(len(mono) / block_frames)
    padded = np.pad(mono, (0, blocks * block_frames - len(mono)))
    rms = np.sqrt(np.mean(padded.reshape(blocks, block_frames) ** 2, axis=1))
    speech = rms > .009
    lookahead = speech.copy()
    for shift in (1, 2):
        lookahead[:-shift] |= speech[shift:]
    gains = np.ones(blocks)
    gain = 1.0
    for i, active in enumerate(lookahead):
        target = .35 if active else 1.0
        speed = .95 if target < gain else 1 - math.exp(-.02 / .25)
        gain += (target - gain) * speed
        gains[i] = gain
    frame_gain = np.interp(np.arange(len(mono)), np.arange(blocks) * block_frames, gains)
    return frame_gain, np.repeat(speech, block_frames)[:len(mono)]


def resolve_cues(config, boundaries):
    if len(boundaries) < 2 or boundaries[0] != 0 or any(
            not math.isfinite(value) or (i and value <= boundaries[i - 1])
            for i, value in enumerate(boundaries)):
        raise ValueError('Expected increasing finite scene boundaries from zero')
    resolved = []
    for cue in config['effects']:
        shot = cue['shot']
        if type(shot) is not int or not 0 <= shot < len(boundaries) - 1:
            raise ValueError('Invalid SFX shot index')
        if not math.isfinite(cue['gain_db']) or not -60 <= cue['gain_db'] <= 0:
            raise ValueError('SFX gain must be finite and between -60 and 0 dB')
        start = boundaries[shot]
        span = boundaries[shot + 1] - start
        at = start + cue.get('offset_seconds', 0) + cue.get('shot_progress', 0) * span
        if not math.isfinite(at) or not 0 <= at < boundaries[-1]:
            raise ValueError('SFX cue outside the episode')
        resolved.append({**cue, 'at_seconds': at})
    return resolved


def verified_asset(directory, name, provenance):
    path = (directory / name).resolve()
    if Path(name).name != name or name not in provenance['assets']:
        raise ValueError('Use a named asset from the sound provenance register')
    if hashlib.sha256(path.read_bytes()).hexdigest() != provenance['assets'][name]:
        raise ValueError('Sound asset changed; update provenance and review it before use')
    return read_asset(path)


def music_track(config, count, envelope, assets, provenance):
    enabled = config.get('enabled', False)
    if not isinstance(enabled, bool):
        raise ValueError('Music enabled must be a boolean')
    if not enabled:
        return np.zeros((count, 2))
    if not math.isfinite(config['rms']) or not 0 < config['rms'] <= .1:
        raise ValueError('Music RMS must be finite and within 0..0.1')
    bed = verified_asset(assets, config['asset'], provenance)
    bed = np.tile(bed, (math.ceil(count / len(bed)), 1))[:count]
    bed *= config['rms'] / max(np.sqrt(np.mean(bed ** 2)), 1e-9)
    t = np.arange(count) / RATE
    duration = count / RATE
    fade = np.clip((t - .4) / 1.1, 0, 1) * np.clip((duration - t) / 1.2, 0, 1)
    return bed * (envelope * fade)[:, None]


def mix(args):
    output = args.output.resolve()
    if not output.is_relative_to((ROOT / 'out').resolve()):
        raise ValueError('Private mixes must stay inside ignored out/')
    stem_path = output.with_name(output.stem + '.soundtrack.wav')
    report_path = output.with_suffix('.json')
    if any(p.exists() for p in (output, stem_path, report_path)):
        raise ValueError('Mix outputs exist; choose a fresh name')
    props = json.loads(args.props.read_text(encoding='utf-8'))
    config = json.loads(args.cues.read_text(encoding='utf-8'))
    resolved = resolve_cues(config, props['cues'])
    provenance = json.loads((args.assets / 'provenance.json').read_text(encoding='utf-8'))
    duration = math.ceil(props['cues'][-1] * 30) / 30
    count = round(duration * RATE)
    decoded = subprocess.run([args.ffmpeg, '-hide_banner', '-loglevel', 'error', '-i', str(args.narration),
                              '-f', 'f32le', '-ar', str(RATE), '-ac', '2', 'pipe:1'], check=True, capture_output=True)
    voice = np.frombuffer(decoded.stdout, dtype='<f4').reshape(-1, 2).astype(float)
    if len(voice) > count:
        raise ValueError('Narration exceeds the episode clock; do not truncate spoken words')
    voice = np.pad(voice, ((0, count - len(voice)), (0, 0)))
    envelope, speech = duck_envelope(voice)
    if not np.any(speech):
        raise ValueError('No audible narration detected; inspect the input before mixing')
    music = music_track(config['music'], count, envelope, args.assets, provenance)
    effects = np.zeros_like(voice)
    for cue in resolved:
        sound = verified_asset(args.assets, cue['asset'], provenance) * 10 ** (cue['gain_db'] / 20)
        start = round(cue['at_seconds'] * RATE)
        if start + len(sound) > count:
            raise ValueError('SFX tail extends past the film; adjust the cue rather than truncate it')
        length = len(sound)
        effects[start:start + length] += sound[:length]
    soundtrack = music + effects
    combined = voice + soundtrack
    peak = float(np.max(np.abs(combined)))
    headroom_gain = min(1.0, .82 / max(peak, 1e-9))
    write_wav(output, combined * headroom_gain)
    write_wav(stem_path, soundtrack)
    report = {"human_listening_approved": False, "music_enabled": config['music'].get('enabled', False), "duration_seconds": duration, "sample_rate": RATE,
              "music_rms_during_speech_dbfs": db(np.sqrt(np.mean(music[speech] ** 2))),
              "narration_rms_during_speech_dbfs": db(np.sqrt(np.mean(voice[speech] ** 2))),
              "peak_dbfs": db(peak * headroom_gain), "master_gain_db": db(headroom_gain),
              "cue_clock": resolved, "narration_sha256": hashlib.sha256(args.narration.read_bytes()).hexdigest(),
              "props_sha256": hashlib.sha256(args.props.read_bytes()).hexdigest()}
    report_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    if args.stage_for_remotion:
        staged = ROOT / 'public/private-review-audio' / output.name
        render_props = output.with_name(output.stem + '.render-props.json')
        if staged.exists() or render_props.exists():
            raise ValueError('Private render inputs exist; choose a fresh mix filename')
        if not staged.resolve().is_relative_to((ROOT / 'public').resolve()):
            raise ValueError('Private audio staging must remain inside this checkout')
        staged.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(output, staged)
        render_props.write_text(json.dumps({**props, 'audioSrc': 'private-review-audio/' + output.name},
                                          indent=2) + '\n', encoding='utf-8')
    print(f"Mixed {duration:.3f}s with {len(resolved)} effects; peak {report['peak_dbfs']:.1f} dBFS")
    print(f"Music during speech: {report['music_rms_during_speech_dbfs']:.1f} dBFS; narration: {report['narration_rms_during_speech_dbfs']:.1f} dBFS")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    assets = sub.add_parser('assets')
    assets.add_argument('--assets', type=Path, default=ROOT / 'public/ourbites-audio')
    build = sub.add_parser('mix')
    for flag in ('narration', 'props', 'cues', 'output'):
        build.add_argument('--' + flag, type=Path, required=True)
    build.add_argument('--assets', type=Path, default=ROOT / 'public/ourbites-audio')
    build.add_argument('--ffmpeg', default='ffmpeg')
    build.add_argument('--stage-for-remotion', action='store_true',
                       help='Write private render props pointing to the mixed WAV; staging folder is Git-ignored')
    args = parser.parse_args()
    if args.command == 'assets':
        make_assets(args.assets)
    else:
        mix(args)
