f="$1";n=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f");rm -f /tmp/s_*.jpg
for i in $(seq 0 29); do ffmpeg -v error -y -ss $(python3 -c "print(round(1.5+$i*($n-3)/29.5,2))") -i "$f" -frames:v 1 -vf scale=480:-1 /tmp/s_$(printf %02d $i).jpg; done
ffmpeg -v error -y -i /tmp/s_%02d.jpg -vf tile=5x6 -frames:v 1 "$2"
