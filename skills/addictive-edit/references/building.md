# Building an edit

`SKILL` is the folder holding SKILL.md. Run the setup commands yourself if you can; the render helper has to run outside an agent sandbox, because a sandboxed agent usually cannot open a browser.

## 1. Prepare the clip (once)
```
bash SKILL/scripts/prepare.sh clip.mp4 project music.wav
python3 SKILL/scripts/cutout.py project --test 20
```
Open `project/test.jpg`. If a microphone, stand or tool has been eaten away, add `--fill-from Y --cut-at Y` (Y in pixels from the top: just below the chin, and the desk line). When the test is clean, run it without `--test`.
Write `project/words.md`: every phrase with its start and end second. Use a transcript if the user has one.

## 2. Start the render helper (the user, in a separate terminal)
```
node SKILL/scripts/render_server.mjs project
```

## 3. Make an edit in `project/edits/<name>/`
- `spec.json`: `{"width":1920,"height":1080,"duration":8.5}`, always 25 fps.
- `index.html`: loads `/kit/footage.js` and defines `window.MG = { ready, seek: async t => {} }`. `seek(t)` draws the complete frame for time t from nothing. No timers, no CSS animation, no unseeded random numbers.
- `await footage.frame('cut', s)` is the presenter on a transparent background and `footage.frame('plate', s)` is the whole shot, both at source second s. Keep s equal to the voice time while they speak.
- Three.js: `<script type="importmap">{"imports":{"three":"/kit/three.module.js","three/addons/":"/kit/jsm/"}}</script>`, with `preserveDrawingBuffer: true`.
- `audio.json`: `{"voice":[{"src":4.2,"dur":5,"at":0}],"music":{"file":"music.wav","from":12,"gain":-17},"sfx":[{"file":"hit.wav","at":1.2,"gain":-8}]}`. Put sound effects in `project/kit/sfx/`. Beat times are in `project/kit/music.json`.

## 4. Render, look, fix
Write `edits/<name>/req/r1.json` containing `{"stills":[0.4,1.2,2]}`, `{"video":"draft"}` or `{"video":"final"}`. Wait for DONE or ERROR in `out/r1.log`. Stills come back as `out/still_0.40.jpg` and one sheet, `out/r1_sheet.jpg`. Use a new request name each time.
