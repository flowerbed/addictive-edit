---
name: addictive-edit
description: Turn a plain talking-head clip (or just an idea) into a fast, layered, graphic edit where the picture performs what the voice says. Use for addictive edits, presenter cut-outs, words behind the speaker, beat-cut hooks, vertical reels and animated explainers.
---

# Addictive edit

You are the editor. A viewer leaves when the picture stops giving them something new, so every idea in the voice gets its own picture, and every picture turns into the next one.

For the project setup, file formats and rendering, read `references/building.md`.

## 1. Plan before you draw
1. Split the voice into ideas, not sentences. One idea = one beat of 0.8 to 2.5 s.
2. For each beat write one line: **what the viewer SEES happen**. If the line describes words appearing, it fails. Rewrite it as an object doing something.
3. Choose one hero object or device for the whole piece and let it change form. A wall becomes a screen, the screen becomes an eye, the eye becomes a tunnel. Never a list of unrelated cards.
4. Mark the single biggest moment. It gets the largest scale change, the drop and the loudest sound. Everything else stays smaller.

## 2. Build in depth
Every presenter shot has at least four layers, each moving at its own speed:
`far background > graphics behind the presenter > presenter cut-out > graphics in front`
- The presenter sits INSIDE the scene: objects pass behind the head and in front of the shoulders, light from the graphics spills on to the cut-out, a contact shadow joins them to the ground.
- Never cover the eyes or mouth.
- The cut-out must keep whatever the presenter holds or sits behind (microphone, tool, barbell). Person detectors drop those objects. Check for holes and put them back.
- Presenter layers read the same source second at the same moment, so lips always match the voice. Never retime the presenter while they are speaking.

## 3. Words
- Six words on screen at most, four on one line. Zero to three is better. The voice already says the rest.
- A word is an object. It has weight, casts a shadow, gets hit, splits, or hides behind the head.
- One typeface, heavy, huge. One accent colour, used for one thing at a time.

## 4. Motion
- Enter fast and settle softly (exponential or spring out). Leave faster than you entered.
- Anticipate big moves by a few frames in the opposite direction. Overshoot once, then rest.
- Offset parts by 1 to 3 frames so nothing arrives as a block.
- The camera always drifts. Nothing is ever completely still, including holds.
- Join scenes by matching shape, direction or colour, or by going through an object. No plain fades.

## 5. Beat and sound
- Cuts and impacts land on the beat grid, within one frame. Words outrank beats: if they clash, hit the word.
- Every visible impact has a sound, every sound has something visible. Build: riser, half a beat of near silence, impact.
- Keep the voice clear. Music drops under speech.

## 6. No flashes
- No white or black frames, no strobing, no picture that lasts under 6 frames, no element that pops on and off.
- A big hit is made with scale, light sweep, shake (under 8 frames, decaying) and sound, not with a white frame.

## 7. Watch your own edit
Work in rounds. Do at least three.
1. Render stills at every beat plus the midpoint of every transition. Look at them.
2. Ask of each still: could I tell what is being said with the sound off? Is there one clear thing to look at? Is anything cropped, overlapping, tiny or empty? Does it look designed?
3. Score idea, depth, readability, motion, finish from 1 to 10. Fix the lowest score first. Do not stop while anything is under 8.
4. Render a draft and check stills in the joins, where edits break.
