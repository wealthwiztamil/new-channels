# cloud.sh <item> <out.mp4>: script -> finished video, on any machine. item: fintech/001 or cuts/fintech001-calc
set -e
cd /home/claude/v3; mkdir -p a au ch done st3 film
[ -f film/enr_a1_0000.jpg ] || for f in ../film_enr/*.mp4; do n=$(basename $f .mp4); ffmpeg -v error -i $f -start_number 0 -q:v 3 film/enr_${n}_%04d.jpg; done
curl -s -o /dev/null localhost:8765/k2.html || { setsid python3 -m http.server 8765 >/dev/null 2>&1 & sleep 2; }
L=$(python3 auto.py "$1"); echo "$L"; k=$(echo "$L" | tail -1 | cut -d' ' -f1); echo "$k" > /tmp/key
if [ -z "$ALLOW_MISSING" ] && ! echo "$L" | tail -1 | grep -q "missing: 0"; then echo "VOICES MISSING, not made"; exit 3; fi
rm -f ch/${k}_[0-9]*.mp4
case "$1" in cuts/*) python3 tallx.py $k "$(python3 -c 'import auto;print(auto.R.rstrip("/"))')";; esac
python3 b2.py fx $k; python3 mix3.py $k
N=$(nproc); for w in $(seq 0 $((N-1))); do python3 chunk2.py $k $w $N > cq_$k$w.log 2>&1 & p="$p $!"; done; bad=0; for x in $p; do wait $x || bad=1; done; [ $bad = 0 ] || { echo "DRAWING STOPPED"; tail -n 6 cq_$k?.log; exit 4; }
ls ch/${k}_[0-9][0-9][0-9].mp4 | sort | sed "s/^/file /" > l_$k.txt
ffmpeg -v error -y -f concat -i l_$k.txt -i mix_$k.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$2"
grep -hiE "error|word\?|^E " cq_$k?.log | sort | uniq -c | head || true
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 "$2"; ls -la "$2"
