# Video engine (branch `engine`)
The look the owner approved the direction of on 27 Dec 2026. Kept apart from `main`, so that the small jobs there stay fast.
- `v3/` draws the videos: `k2.js` to `k6.js` (engine), one `<key>.js` per video, `samples.py` (which recorded line goes where), `b2.py stills <key>` (check pictures first), `sh fin3.sh <key> "<name>"` (whole video into `done/`). Recorded lines are read from `v3/a/<key>_<line>.wav`; they are the owner's voice and are NOT here.
- Paths in the scripts expect `/home/claude/v3` and `/home/claude/ast`.
- `film_enr/*.mp4`: the realistic engine scenes. Unpack: `ffmpeg -i film_enr/a1.mp4 -start_number 0 -q:v 2 v3/film/enr_a1_%04d.jpg`, the same for the others.
- `ast/`: Blender scripts (`pip install bpy`): `rooms.py` (rooms with screens), `old.py` (stone inscription, palm leaf; its letters: `old_text.py`), `fin.py`, `sc.py`. Models and textures come from Poly Haven (CC0) and are not copied here. `ast/out` holds the finished pictures.
- `three/`: the dolls. Build: `npm i`, then `npx esbuild mkb.js --bundle --charset=utf8 --outfile=../v3/mkb3db.js`.
