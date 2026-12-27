k=$1; o="done/$2.mp4"; cd /home/claude/v3
curl -s -o /dev/null localhost:8765/k2.html || { (cd /home/claude/v3; setsid python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 2; }
python3 b2.py fx $k && python3 mix3.py $k || exit 1
for w in 0 1; do python3 chunk2.py $k $w 2 > cq_$k$w.log 2>&1 & done; wait
ls ch/${k}_[0-9][0-9][0-9].mp4 | sort | sed "s/^/file /" > l_$k.txt
ffmpeg -v error -y -f concat -i l_$k.txt -i mix_$k.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$o"
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 "$o"; ls -la "$o"; ffmpeg -hide_banner -i "$o" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; cat cq_$k?.log | grep -iE "error|word|C " | head
