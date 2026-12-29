---
name: real-estate-blender-visualization
description: Build or revise an editable Blender real-estate map film from a reference reel, GIS context, parcel evidence and building studies. Use for aerial tours, textured facades, staged reveals, illuminated building outlines, projected labels, publisher changes, camera matching and frame-by-frame review.
---

# Real-estate Blender visualization

Start in a **copy** of the target production folder. Run commands from that project root, not from the skill directory. This skill includes a [register checker](scripts/check_register.py). Other paths, scripts, assets and frame numbers below refer to the worked Sector 150 production, not files bundled with the skill. Adapt or implement the corresponding steps for the target project. Never reuse the example's property claims as defaults.

## Choose the shortest safe path

- **Live Blender session:** if [Scales Blender MCP](mcp/README.md) is connected, call `blender_status` and `scene_info` first. Confirm the open file is the intended working copy before changing it. Background Blender commands do not require MCP.
- **Same edit, new wording, highlights or approved logo:** change the source of the affected layer, proof its states, regenerate the overlay sequence, encode and compare. Preserve filenames and reload the strips or reopen the live edit. Do not reassemble an existing delivery scene. Never regenerate reference crops over approved artwork.
- **Flat buildings or poor contrast:** compare a wide view, a shell and two finished elevations before changing the grade. Fix surface scale, glazing, shadow separation and daylight first. A highlight is not a substitute for readable architecture. Rebuild the map for shader or light changes; an outline alone needs only the graphics pass.
- **New buildings or plot plan:** adapt `sites.py` and `towers.py`, then rebuild the geometry package, scene, graphics and edit. Re-fit the camera if landmarks or the coordinate frame changed. Never run `build.py` over an artist's only `.blend`.
- **Same visual language, new area:** reuse the materials, camera math, typography and animation primitives, not Noida's locations, labels, claims, timing, watermarks or voice script. Require a new origin, rights-cleared source pack and dated property register. A fresh visual study is needed only for a different reference or timing. Keep locked reference data separate from delivery renders.

Follow the target project's build guide. In the examples below `py` runs Python 3.13 with the production requirements and `BLENDER` is the executable:

```sh
S=blender/scripts
py() { uv run --quiet --python 3.13 --with-requirements "$S/requirements.txt" python "$@"; }
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
```

### Replacing a publisher

Separate publisher identity from developer logos, map attribution and evidence. Obtain the complete mark from the client's official site or approved kit, including any partner lockup. Keep original files, source URLs, checksums and permission status. Check social links independently: the worked case uses the URRBO / eXp India mark, **Urrbo Group**, `urrbo.com` and `@urrboglobalrealty`, not four versions of the same string. Do not copy these defaults to another client.

1. Set `publisher.py`, cache originals in `research/company_logos/` and run `py "$S/marks.py" --publisher-only`. Trim transparent margins only, preserve aspect ratio and check the mark on the actual moving background. Use a suitable official icon for a light follow card, not a crop from the dark header.
2. Audit every publisher surface: corner, both ticker phrases through a complete wrap, source footer, closing eyebrow, end credits, follow name/icon/handle, spoken line, subtitles, VSE strip and scene properties, MP4 title, artist and comment. Update the cue sheet and rebuild the voice and mix if spoken copy changes. Confirm pronunciation with the client. The reference side of a comparison must keep the original.

## 1. Lock picture and evidence before modeling

1. Probe the actual guide with `ffprobe -v error -show_streams -show_format -of json <file>` and list **presentation** timestamps. Use the picture clock. The example has 2,594 frames stepping by 512/15360 s, not the 86.59 s container duration. Source frame `i` is PNG `f%04d` with `i`, Blender frame `i+1`, audio offset `i*1600` at 48 kHz / 30 fps. For a fractional rate compute each sample boundary from its rational timestamp, not repeated rounded increments.
2. Adapt the frame count, mask, matrix, dimensions and timebase guards in `analysis/measure.py` and `space.py` first. Use a new cache for a new reference. Measure every frame; review keyframes and every fifth frame to find beats, then all frames near a switch. Example: `py analysis/measure.py --strip 796:826 --crop 50 350 710 850 --width 180 --columns 6`. Compare scene scores with masked forward/backward Lucas-Kanade tracks and RANSAC inliers. Track curbs through a spike: F437/545/693 were flights; F1301 was a new golf layer, not a cut.
3. Record time, subject, panel bounds, cap height, inter-letter spacing, shadows, fades, heads, ground and lighting. Separate label changes from builds and scoreboard changes. Enter scene starts, representative stills and all event starts in `analysis/report.py`; every scene start needs an event. Review the complete storyboard and `documentation/frame_index.csv` before opening Blender. Preserve the original study when making an adaptation.
4. For each visible plot, keep the guide's spelling, status and frame, independent document references, dates, plot/phase, promoter, and any **separate** evidence of title. A certificate, site centroid, press clipping and developer mark answer different questions. Leave unknowns null. Store schematic locations in a display-only layer. Never close a ring from north/south/east/west extrema or assign land to an unidentified locator.

## 2. Register the district, not just the hero site

- Cache permitted authority layers and named OSM ways, with IDs, attribution, dates and raw geometry. Test administrative containment, route end joins, axis order, self-intersections, areas and neighboring overlaps. When a query misses a boundary, extend the search and merge by way ID. Never use a municipal boundary as a sector boundary. Separate planned transport from mapped transport.
- Convert longitude/latitude to a local metric frame with east +X, north +Y, up +Z. Prefer a suitable projected CRS and subtract a local origin. This small-area example uses `(lonlat - [77.485,28.43]) * [97960,110840]`; do not take those constants elsewhere. Reproject the orthoimage from its own CRS. Use the shallowest view to size the far plate. The Noida near plate spans 5,120 m; the 20,480 x 24,800 m district extends farther north. Do not infer survey precision from a fine texture.
- The [register contract](README.md#check-a-site-register) uses `sites.json` keyed by site, `buildings.json` keyed via `group`, an `assets/maps/layout.json#/...` pointer per display polygon, and reference PNGs. Supply `coordinate_source` for a non-OSM centroid and `title_source` for any asserted owner. Keep the unmodified evidence geometry and a distinct inset render pad. Update the generator, not only its output.
- Rebuild `sites.py`, `ground.py`, `district.py` as required, then run the included cross-check. It rejects a missing evidence frame, unsupported owner/coordinates, orphaned or intersecting cores, a pad revealed after its tower, and invalid rise or reset keys. It does **not** verify the truth or currency of a document.

```sh
SKILL=.github/skills/real-estate-blender-visualization
uv run --with-requirements "$SKILL/requirements.txt" python "$SKILL/scripts/check_register.py" . \
  --csv research/plot_information/register.csv
```

## 3. Model by silhouette and animate from grade

Group exterior photographs, sanctioned drawings, developer renders and guide close-ups by site, viewing angle and date. Trace massing first: footprint, podium, gaps, core count, crown profile, floor rhythm, recesses, balcony rails and glazing. Model only detail that survives the final camera. Log which traits are inferred. Do not promote a floor count to a measured height.

Use `geometry.py` to batch faces, assign material indices and share one mesh per profile. Build collections per development and place independent actors for staggered rises. Use `assets/buildings/residential.blend` via **File > Append > Object** as unplaced studies. Adapt `towers.py` and `gardens.py` for new forms. Use Geometry Nodes only when editable scatter or a variable facade array is worth it: instance on points, set a stable seed, subtract paths/courts and building envelopes, and test evaluated extents. The tested Noida build uses shared meshes and seeded placement instead of a node dependency.

**Finish the elevations at camera scale.** Avoid one flat color per tower or a building photo stretched over every face. In `facades.py` the `clad` function uses prototype-local coordinates, facade direction, first floor and floor pitch to make `Elevation courses` UVs. Use a separate planar mapping on roofs. Align glass to the slabs, vary blinds and reflection intensity with a fixed seed, then shift U per actor without moving floor lines. The example uses 24 bays by 12 floors, separate panel joints, roof screens and a `Sky exposure` attribute darker at grade. Only replace slots on the residential meshes; the base palette is shared with streets and props.

Cache licensed scans before the build. Use sRGB albedo, non-color roughness and non-color OpenGL normals through a Normal Map node. Neutralize the average albedo before tinting; keep exposed concrete, plaster, metal and glazed bays distinct. The example uses normal strength 0.48/0.68 for plaster/concrete and roughness 0.23/0.32 for glass/metal. `district.py` bakes the two seeded sheets; `build.py` packs them with the six scanned maps. Reopen offline, check packed images, UVs and attributes, then compare wide, unfinished, warm stone and white elevations (F385, F488, F663 and F841). The surface treatment is illustrative, not evidence of as-built finishes.

Keep each origin at its base. In `build.py` use constant visibility, local Z scale and auto-clamped Bezier keys. Inspect the last hidden, first visible and settled frames. G rose in 11 overlapping nine-frame moves F608-655. L used three 11-frame moves starting F797, F811 and F825, **not** simultaneous towers. Do not scale the footprint with the height.

Use two clocks for a repeated reveal. The opening teaser has **absolute** height keys, `(282,1), (285,.76), (288,.43), (290,.20), (292,.006)`, and hides at F293. Its G/L contact channels retract on the same keys. The later builds have **relative** offsets from each actor's `rise_frame`. A single hard reset at F283 deleted a third of a second of animation. Keep the pad cue independent of both. For a moving aerial, project each ring to the next frame, erode it in world space, and count green pixels before the roofs obscure the lawn. That found A-1 at F276, Palm at F289, southeast at F292, Eldeco at F345 and the last bank at F410. The first A-1 row rises seven frames after its lawn; its three row offsets in mesh order are 4, 0, 8. Use paired crops, not a single wide shot, to choose the order.

## 4. Solve the camera and screen graphics together

1. Start with at least four well-separated ground controls per important pose. Test orthographic and long perspective against both bases and roofs. For Noida, `focal_px=3284`, a 36 mm **vertical** gate and 1280 native pixels give 92.3625 mm. `space.py` projects both the 3D camera and the screen guides. Do not fit a separate hand-drawn spline for pins.
2. Fit yaw, elevation, target XY and focus scale at fixed focal length. Track both directions, distribute drift primarily over travel, interpolate with PCHIP, and smooth weak holds only. Preserve strong two-frame impulses. Rebuild `ground-tracks.npz` when the source or masks change; its cache key only checks frame indices. Confirm zero-based coordinates against Blender's bottom-up normalized camera with a Y flip.
3. Project lot contours in world space. Do not draw them through towers. In `callouts.diagram` the proxy for each visible core is the projected convex hull of its base and roof at the current height. Subtract these silhouettes from the screen-space wash **before** adding type. Use a rendered depth or object matte instead for complex structures. Both the native wires and the screen sweep use `space.grid_start`.
4. Fit the **ink** of the actual font, not its nominal point size. `panels.footer_lines` reserves 6 native pixels per side; beyond a 1.2:1 natural-to-available width ratio it wraps at a comma or a balanced word boundary. Grow the band **and** the reserved height, preserve the logo area, and reject an unbreakable line. The source canvas uses a 1.5x output multiplier. Reserve heading, counter, legal cards and CTA first. Keep dense rosters in fixed lanes; move endpoints, not entire rows. Check every frame for clipping, collisions, missing required IDs and readability over bright lawns and dark roads.
5. Measure a state change from separate crops of the heading, border, cell interior, symbol and site trim. For this reel, L's total and card change at F843, outline F844 with the old ID, curb near F851 and completed check around F855. Gray dashes draw from the left, not outwards from the middle. `analysis/compare.py` uses the three top rows of each cell to identify its state, a quiet interior patch to measure fill, and the center to count ink. Calibrate any new thresholds on the **reference itself** before judging the master.
6. For typed prompts, measure button saturation against the moving ground, not just the brightness of a white panel. Share placement and fade timing with the collision reservations (`panels.action_rows`). Typeset prefixes in the full phrase's box. Measure the caret's own blink sequence across multiple cycles and include spaces in its advance. In `analysis/compare.py`, isolate the tall caret and its compression fringe before measuring the rightmost ink. Compare both pixel error and the frames when each edge moves; a missed space can be smaller than the font-fit tolerance. Check the detector with a one-frame delay.

### Make a featured building stand out

Use `focus.py` **before** labels in the straight-alpha pass. A static plot glow does not trace a building. Set `CIRCUITS` to the actual featured sites and record first motion, full lap and first clear frame. Keep status colors separate. Use pad-only strokes for empty proposals; never invent buildings or parcel outlines for unknown locations.

1. Transform the prototype hull by each actor's scale, yaw, base and current rise height. Project it with the live pose. Mask the plot line behind buildings; draw tower strokes far to near and clear hidden parts under nearer envelopes. Convex masks are suitable for these simple masses. Use object IDs/depth for concave silhouettes, overhangs or foreground obstructions.
2. Wind clockwise in screen coordinates, **append the first point** and travel by cumulative projected length. Anchor the seam at the upper intersection with the projected horizontal midpoint. Choosing a roof vertex instead made the light jump during an orbit. Leave a pale line behind a moving white tip, soften the halo, complete the return edge, briefly hold and fade. Dim only the surroundings; do not wash out the windows or labels.
3. Time each stroke to its own actor. Use `rise_frame + rise_frames` for a new tower and stagger already-standing shells when the callout arrives. Here G starts F617–655 and L F808/822/836. The tested 1080-wide weights were 1 px / 14 frames per lap at district scale, 2 px / 21 frames for shells and 3 px / 21 frames for close-ups. Fade by 18, 32 and 33 frames respectively. Track a full lap and neighboring frames through turns, overlap, closure and exit. Verify that every active cue lasts long enough.

## 5. Light, proof, then render

The Urrbo preset is EEVEE, Standard/None in both scenes, cool world strength 0.48, warm key at 46 degrees elevation, azimuth -21, energy 3.15 and angular diameter 6.5 degrees, cool non-shadowing fill at 0.55. The earlier 57-degree, softer key flattened the walls. Look for roof clipping, readable recesses, separation between similar neighbors and contact at grade, not just a brighter frame. Keep the map subdued and use a world-space RGB contact mask for existing/G/L. Use 12 samples for a look, 20 for this master. Measure real hardware and VRAM before adding samples; judge thin lines at full size and at phone size.

```sh
"$BLENDER" -b blender/project.blend --python-exit-code 1 -P "$S/render.py" -- \
  --frames 0 227 385 488 608 636 637 638 639 663 797 811 825 828 829 830 831 857 870 2226 2593 \
  --samples 12 --version study
py "$S/graphics.py" --proof study
```

Inspect `renders/preview/study-comparison-1.jpg` **before** a full run. Check geometry, then rise order and flights, then lighting, wording, leaders and exit frames. Keep shot-specific samples and a cause/fix/result log. `render.py --range` is inclusive and replaces production images, not previews.

## 6. Package and verify the actual encode

- Use approved audio only. Deliver a timed voice sheet, mono speech, score and effects stems plus frame-length stereo mix. Listen for number merging: in Hindi, inserting a postposition between “150” and “six” separated two facts. Try phrases in context with the music, not solely in isolation. ASR is a flag, not pronunciation signoff.
- **New recording, locked picture:** keep the original take and fit pauses to the picture cues before changing speech speed. Log source cuts and actual onsets, retime subtitles and remix from separate stems. The cuts in `rudra.py` are specific to that recording. Only use `deliver.py --audio-only` on an approved picture master. Verify the video stream hash is unchanged and check each spoken interval against the decoded audio.
- Assemble a live scene, straight-alpha sequence and mix in the VSE. Keep external paths relative. Reopen and run `handoff.py`. Use `deliver.py` to composite RGB before the single BT.709 conversion, H.264 High CRF 15, CFR, AAC 48 kHz and fast start. Update its dimensions, frame rate, credits and audio language for another film.
- Adapt `analysis/compare.py` to the actual scene count, timestamps, masks, status positions, expected events and audio checkpoints. Decode every presentation frame. Verify count, PTS, offsets, loudness, black/frozen images, texture flags, pass-to-encode error and isolated motion. Inspect all story beats, extrema and the opening/closing frame. Use `--native` with the **one-based** Blender frames just rendered as `native-final-####.png`; the PNG-to-PNG test is independent of codec loss. Never present SSIM, optical-flow agreement or mathematical projection accuracy as proof of land ownership or pixel identity.
- Check the actual encode, not just the design files. For a white mark on a dark wash, match its alpha template to the decoded corner and test the old publisher as a negative control. For moving highlights, measure brightness gain along the projected moving tip versus the same unlit map. The Urrbo audit used 19 close-up probes and checked the mark on all 2,594 frames. Update the template dimensions, crop, `LIGHT_FRAMES` and thresholds for another edit. Inspect the actual follow card, credits and audio as separate checks.
- Keep the final digest with `documentation/qa.json`, reference-linked feedback and lessons learned. Record unresolved rights, evidence and spoken-name review before anyone publishes. Update this skill when a new case changes these decisions.
