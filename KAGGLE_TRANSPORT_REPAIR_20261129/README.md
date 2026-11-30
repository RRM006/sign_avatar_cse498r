# Kaggle source archive transport repair

The original local upload and source archive hashes match. The reported Kaggle error means its
source_snapshot.zip path is missing, has a different size, or has different bytes. ZIP extraction
by the platform is a possible cause; the user's mounted file listing has not been observed here.

## Use

1. Keep the existing private full-feature dataset. Do not re-extract videos or edit its manifests.
2. Create a SECOND private Kaggle dataset titled BdSL Full V1 Code Recovery. Upload only
   SOURCE_SNAPSHOT_BASE64.txt from this kit. This is encoded original code, not feature/video data.
3. Import notebooks/00_preflight.ipynb from this kit into Kaggle. Use these repaired wrappers
   for later 01 through 09 notebooks too; model commands/order/seeds are unchanged.
4. Add Input: attach BOTH the original feature dataset and the new code-recovery dataset.
   There must still be exactly one feature package with UPLOAD_MANIFEST.csv and CODE_SNAPSHOT.json.
5. Run the notebook from the top. If the source archive was lost/changed, the wrapper decodes the
   exact original bytes, requires the original size/hash, stages only declared payloads in working
   storage and runs the original transport/snapshot/package checks. Inputs stay unchanged.
6. Require package PASS and then actual notebook-00 GPU/environment/benchmark results before
   starting model training. If another payload fails, preserve that exact error; checks remain strict.
7. Training resume still attaches each notebook's newest saved output. TRANSPORT_RECOVERY.json
   records the wrapper correction. This kit does not change source model code, splits or feature hashes.

No Kaggle upload, notebook execution, training or final test was performed to build this kit.
The repaired wrappers are additional files; original ten notebooks and immutable package are retained.
