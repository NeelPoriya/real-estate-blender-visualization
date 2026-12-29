# Real-estate Blender visualization

An agent skill for making editable aerial property films in Blender. It covers map and parcel research, camera matching, textured buildings, animated outlines, publisher branding, voiceover timing and final frame review.

## Install

From the root of a project:

```sh
git clone https://github.com/NeelPoriya/real-estate-blender-visualization.git .github/skills/real-estate-blender-visualization
```

**Moving to another machine?** [Download the ZIP](https://github.com/NeelPoriya/real-estate-blender-visualization/archive/refs/heads/main.zip) and follow the [Blender MCP setup](mcp/README.md). The repo includes both the Blender add-on and its matching MCP server. Neither is required to use the skill or the site checker on its own.

Example prompt: **Use the real-estate-blender-visualization skill to plan an aerial district tour from my reference reel and site register. Flag unverified parcel boundaries before modeling.**

The [skill](SKILL.md) uses a Sector 150 production as a worked example. Its timecodes, file paths and Blender commands describe that project, not a bundled scene generator. Supply your own production folder, rights-cleared assets and dated property evidence.

## Check a site register

The [checker](scripts/check_register.py) requires Python 3.10+ and Shapely. Run from the production root:

```sh
SKILL=.github/skills/real-estate-blender-visualization
uv run --with-requirements "$SKILL/requirements.txt" python "$SKILL/scripts/check_register.py" . \
  --csv research/plot_information/register.csv
```

It reads `research/plot_information/{sites,buildings}.json`, `assets/maps/layout.json`, `documentation/frame_index.csv` and the referenced `reference/extracted_frames/fNNNN.png` stills. Omit `--csv` to check without writing a report. It checks source references, footprints and reveal timing, not legal title or the truth of a claim.
