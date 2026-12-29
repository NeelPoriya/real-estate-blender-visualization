# Scales Blender MCP

This folder contains both halves of **Scales Blender MCP 1.0.0**. Install them on the same computer. The MCP client starts the server over stdio; the server talks to the Blender add-on on `127.0.0.1:9888`.

## Set up a new machine

Install [Blender 4.2 or newer](https://www.blender.org/download/) and [uv](https://docs.astral.sh/uv/getting-started/installation/). Clone this repository or [download and extract the ZIP](https://github.com/NeelPoriya/real-estate-blender-visualization/archive/refs/heads/main.zip).

1. **Enable the add-on.** In Blender, open **Edit > Preferences > Add-ons > menu > Install from Disk**. Select [`mcp/addon/scales_blender_mcp.py`](addon/scales_blender_mcp.py), not the repository ZIP. Enable **Scales Blender MCP**. In the 3D Viewport, press **N**, open **Scales MCP**, and click **Start** if it is not already listening.
2. **Install the server.** Open a terminal in the extracted repository folder containing `SKILL.md`. Run:

   ```sh
   uv tool install --python 3.13 ./mcp
   ```

   If uv says its tools directory is not on `PATH`, run `uv tool update-shell` and reopen the terminal.

3. **Connect your client.** Choose one option, then restart the client:

   | Client | Setup |
   |---|---|
   | GitHub Copilot CLI | `copilot mcp add blender -- scales-blender-mcp` |
   | Claude Code | `claude mcp add blender -- scales-blender-mcp` |
   | Claude Desktop or another `mcpServers` client | Merge the `blender` entry from [client.example.json](client.example.json) into the existing `mcpServers` object. |

4. **Check the connection.** Leave Blender open. Ask your client: **Call `blender_status`, then `scene_info`. Report the Blender version and object count without changing the scene.** The status should report add-on `1.0.0` and the running Blender version.

If a desktop client cannot find `scales-blender-mcp`, run `uv tool dir --bin` and use the full path to the executable in that directory as `command` (`scales-blender-mcp.exe` on Windows). If the server starts but cannot reach Blender, check the sidebar and matching port.

**Trust:** `run_python` executes Python with Blender's permissions. Use only trusted local clients, do not forward the port, and click **Stop** when finished. The add-on starts automatically in the Blender UI unless you turn off **Start automatically when Blender opens** in its preferences.

## Tools

| Tool | What it does |
|---|---|
| `blender_status` | Is Blender connected; version, open file, ffmpeg present |
| `create_project` | `Downloads/<name>/` with `stills/`, `frames/`, saves the .blend there |
| `save_blend` | Save the current project, optionally to a new path |
| `setup_shot` | 4K / 30 fps / Cycles defaults, seconds → frames, GPU, vertical, transparent |
| `run_python` | Runs bpy code in Blender; variables persist between calls |
| `scene_info` / `object_info` | What's in the scene, transforms, bounds, keyframes |
| `import_model` | .blend .fbx .glb .obj .usd .stl .ply; reports rig and missing textures |
| `add_haze` | Volume cube so light beams read |
| `finish_look` | Soft bloom + gentle vignette (works on Blender 4.2+ and 5.x) |
| `check_in_frame` | Text, labels and cards inside the frame at start / middle / end |
| `render_still` | Draft or final still, shown in chat; final also estimates the full render time |
| `viewport_snapshot` | Instant screenshot of the 3D view |
| `render_animation` | Renders frames in a separate Blender process (Blender stays usable) |
| `render_status` / `stop_render` | Progress, sec/frame, ETA, errors |
| `encode_video` | Frames → H.264 MP4 (ffmpeg, or Blender's video sequencer if ffmpeg is missing) |
| `list_fonts` | Fonts on your machine for text roles |

## Settings

- Port: change it in the add-on preferences, and set `SCALES_BLENDER_PORT` for the server to match.
- `SCALES_BLENDER_BIN`: path to the Blender executable for background jobs, only needed if Blender can't find itself.

## Source

The add-on and server are from [Scales Blender MCP by fuckscales](https://github.com/Ahmednadeem666/fuckscalesstyle/tree/25260d82fc4d0d742aadbfbdd930caa25f9312f9/mcp), under the [MIT license](LICENSE). The setup instructions and client example are for this repository.
