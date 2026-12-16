# Data Journalism Motion

> Bar-chart races, kinetic data posters, Sankeys, compounding and finance visual explainers.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Explainer animation styles). Version 1.2.0.

Produces honest animated data stories: bar chart races, line reveals, Sankey flows, waffle grids, compounding curves, shrinking baskets and big-number posters with labelled sources and zero baselines. Covers data sourcing (World Bank, Our World in Data, FRED and others with licences), honest-chart rules (baselines, per-capita vs total, inflation adjustment, uncertainty), rank-swap smoothing for races, Sankey layout, kinetic number typography, shot recipes, sound and narration, a CSV to race-keyframe JSON script and a runnable Canvas2D template in 16:9 and 9:16. Use when the user says "bar chart race", "data visualization video", "animated chart", "Sankey diagram video", "data journalism", "visualize this dataset", "Polymatter-style economics chart", "stat race" or wants numbers to carry the story.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/visual-capitalist-data-style.git ~/.claude/skills/visual-capitalist-data-style
```

Project-only install: clone into `<your-project>/.claude/skills/visual-capitalist-data-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `visual-capitalist-data-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the visual-capitalist-data-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  energy-race-request.md
references/
  honest-charts.md
  shot-recipes.md
  style-bible.md
scripts/
  csv_to_race.py
templates/
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of Visual Capitalist, Data Is Beautiful, How Money Works. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
