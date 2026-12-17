# The app on Ubuntu (short guide)

The app is a normal web page. A small server that is part of this project shows it in your browser
(Firefox, Ubuntu's default, or Chrome). It works only on the Lab PC itself, at
**http://127.0.0.1:8765/**.

## Start and stop

1. Open a terminal (`Ctrl+Alt+T`) and type:

   ```bash
   cd ~/bdsl_avatar_lab
   ./run_ui.sh
   ```

2. The browser opens the app. If it does not, open http://127.0.0.1:8765/ yourself.
3. Keep that terminal open while you use the app. Stop it with `Ctrl+C` in the terminal.
4. After training has finished, stop and start it again, so it loads the new models.

## Use it

- The status at the top right says what the app can show: *Demo mode* (nothing prepared yet),
  *Models not trained yet*, *Models ready*, or *Test models ready* (short test models).
- Type a Bangla sentence (or choose one in **Example sentences**) and press **Generate**. You see
  the gloss and one avatar per motion model; for a dataset sentence also the recorded movement and the
  original video. **Replay**, **Speed** and **Mirror** control the playback.
- **Play demo** shows the avatar with a short preview animation (not sign language).
- **Study results** (lower on the page) shows the training runs, the validation results and, only
  after the one-time final test, the final results.

## Type Bangla on Ubuntu

*Settings → Keyboard → Input Sources → + → Bangla → Bangla (Probhat)* (or another Bangla layout).
Switch between English and Bangla with `Super+Space`.

## If something does not work

| Problem | Fix |
|---|---|
| Bangla letters show as boxes | `sudo apt install fonts-noto-core` |
| The avatar area stays empty | The page loads its 3D library from the internet the first time: connect once and reload. For no internet at all, run `bash scripts/vendor_web_libs.sh` once (it needs internet one time) |
| `Address already in use` | The app already runs in another terminal; or use `./run_ui.sh --port 8800` |
| "Server not reachable" in the page | The terminal with `./run_ui.sh` was closed: start it again |
| Very slow or black 3D view | Firefox: open `about:support` and check that WebGL is enabled |
| You use the Lab PC over SSH | On your own computer: `ssh -L 8765:127.0.0.1:8765 <user>@<lab-pc>`, then open http://127.0.0.1:8765/ there |

More options: `./run_ui.sh --workspace workspace/subsets/subset_40` (the 40-video test models),
`--device cpu` (keeps the GPU free), `--no-browser`. Each result is saved in `workspace/app_outputs/`.
