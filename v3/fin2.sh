k=$1; o="done/$2.mp4"; G=build3.py; X=p_; case $k in post|us|pre) G=b3d.py; X=p3_;; esac
python3 $G fx $k; python3 mix3.py $k || exit 1
ls ch/${k}_[0-9][0-9][0-9].mp4 | sort | sed "s/^/file /" > l_$k.txt; mkdir -p done
ffmpeg -v error -y -f concat -i l_$k.txt -i mix_$k.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$o"
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 "$o"; ls -la "$o"; ffmpeg -hide_banner -i "$o" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i "$o" -vf "fps=1/7,scale=$([ $k = eng ] && echo 200 || echo 400):-2,tile=$([ $k = eng ] && echo 9x2 || echo 6x5)" -frames:v 1 c_$k.jpg
