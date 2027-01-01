import type {WordCaptionCue} from './word-captions';

export const OURBITES_CAPTION_LAYOUT = {
  maxCharacters: 24,
  maxWidth: 864,
  fontSize: 80,
} as const;

/** Preserve measured word times; only regroup the display lines. Never split a number. */
export const groupCaptionWords = (words: readonly WordCaptionCue[], maxCharacters = 24): WordCaptionCue[] => {
  if (!Number.isInteger(maxCharacters) || maxCharacters < 1) throw new Error('Invalid caption character limit');
  let line = 0;
  let text = '';
  return words.map((word, i) => {
    const candidate = text ? `${text} ${word.text}` : word.text;
    const previous = words[i - 1];
    const newBeat = previous && (previous.lineId !== word.lineId || /[.!?]$/.test(previous.text) ||
      word.startSourceSeconds - previous.endSourceSeconds > .35);
    if (text && (candidate.length > maxCharacters || newBeat)) {
      line++;
      text = word.text;
    } else text = candidate;
    // One exceptionally long word is kept intact; the renderer may wrap it.
    return {...word, lineId: `caption-${line}`};
  });
};
