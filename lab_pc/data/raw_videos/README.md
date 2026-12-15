# Raw videos

The 5,010 dataset videos are named `<Index>.mp4` (`0.mp4` ... `5009.mp4`) and must sit **directly** in
one folder (no subfolders). Choose one way:

**A. Recommended: point the settings at the existing folder (no copying).**
Open `config/lab_pc.yaml` and set, for example:
```yaml
dataset:
  video_dir: /home/YOUR_USER_NAME/datasets/SIGN_LANGUAGE_DATA
```

**B. Use this folder as a link to the existing folder.**
```bash
cd lab_pc
mv data/raw_videos data/raw_videos_info          # keeps this README
ln -s /full/path/to/SIGN_LANGUAGE_DATA data/raw_videos
```

**C. Copy the videos into this folder** (about 67 GB of extra disk space).

Check with `./status.sh` (it says `Videos ... (found)`). The pipeline only reads the videos; it never
changes, moves or deletes them.
