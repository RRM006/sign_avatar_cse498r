# Raw videos: put the dataset videos HERE

**Exact place on the Lab PC:** `~/bdsl_avatar_lab/data/raw_videos/`
(the full path is `/home/<your user name>/bdsl_avatar_lab/data/raw_videos/`; this README file is already in it).

This is the default video folder of the project (`dataset.video_dir: data/raw_videos` in
`config/lab_pc.yaml`). You do not need to change any setting when the videos are here.

## What to copy

- Copy the **complete dataset: all 5,010 video files**. Do not select videos. The study uses every
  video: preparation splits them into train, validation and test on the Lab PC, and it stops with a
  list if any video is missing.
- The files are named after their `Index` in `FinalSheet2.xlsx`: `0.mp4, 1.mp4, ..., 332.mp4`,
  then `784.mp4, ..., 5460.mp4`. The numbers 333 to 783 do not exist in the dataset; that is normal.
- Copy the `.mp4` files **directly into this folder**, not inside a subfolder. Do not rename,
  convert, cut or re-encode them. The program only reads them; it never changes or deletes them.
- Other files from the original video folder (for example a copy of `FinalSheet2.xlsx` or
  `SESSION_LOG.md`) are not needed here: the program reads `FinalSheet2.xlsx` from
  `data/metadata/`. If they are copied anyway, they are ignored.

Size: 5,010 files, about **71 GB** (66.3 GiB). Keep at least **100 GB free** on the disk before
copying, so there is also room for the Python environment (about 8 GB) and the workspace (about
5-15 GB). Check with `df -h ~` (column "Avail").

## How to copy (in a terminal, `Ctrl+Alt+T`)

From a USB drive or external disk (replace `<drive>` and the folder name with yours; `ls /media/$USER/`
shows the drive names):

```bash
rsync -a --info=progress2 --include='*.mp4' --exclude='*' /media/$USER/<drive>/SIGN_LANGUAGE_DATA/ ~/bdsl_avatar_lab/data/raw_videos/
```

If the videos are already somewhere on the Lab PC, use that folder as the source instead, for
example `/media/dhrubo/df/SIGN_LANGUAGE_DATA/`. The trailing `/` after both folder names matters.
If the copy stops, run the same command again: finished files are skipped.

Check that all videos arrived:

```bash
ls ~/bdsl_avatar_lab/data/raw_videos/*.mp4 | wc -l      # must print 5010
```

The setup check also counts them: `bash run_all.sh` step B prints
`Videos: /home/<user>/bdsl_avatar_lab/data/raw_videos (5010 of 5010 dataset videos found)`.
Preparation then records every video's SHA-256 fingerprint, so exact copies are found and kept in
the same set.

## Alternative (no second copy)

If the disk has too little space, leave the videos where they are and write their folder in
`config/lab_pc.yaml`, for example `video_dir: /media/dhrubo/df/SIGN_LANGUAGE_DATA`. That drive must
then be mounted whenever you prepare the data or use the app's reference videos.
