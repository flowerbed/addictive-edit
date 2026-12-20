# Addictive Edit

Teach GPT-6.3 Astra (in Codex) or Claude Code to edit a talking-head clip so that something worth looking at happens on every idea.

It plans the edit as pictures instead of captions, cuts you out of your background, builds each shot in layers around you, lands the hits on the beat, then looks at its own frames and fixes them before it hands anything over.

## Install

```
npx skills add flowerbed/addictive-edit
cd .agents/skills/addictive-edit/scripts && npm install && npx playwright install chromium
pip3 install opencv-python numpy scipy
```

Run the first line from the folder you want to edit in.

You need a Mac (the cut-out uses Apple's built-in person detector), ffmpeg, Node 22+, Python 3 and the Xcode command line tools.

## Use it

Give your agent a clip and say:

> Use the addictive-edit skill on clip.mp4. Plan the beats first, then build it, look at your own stills and keep fixing until every score is 8 or more.

Your agent prepares the clip. You run one command in a second terminal so it can see its renders:

```
node .agents/skills/addictive-edit/scripts/render_server.mjs project
```

## What is inside

- `SKILL.md`: the editing rules
- `references/building.md`: setup, file formats and rendering
- `scripts/`: cut-out, microphone repair, beat map, renderer and sound mix

Bring your own music and sound effects. Nothing here uploads your footage.

Made by AI Samson. MIT licensed.
