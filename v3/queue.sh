cd /home/claude/v3
r(){ [ -f "$3.ok" ] && return; for w in 0 1; do python3 chunk.py $1 $2 $w 2 > cq_$2_$w.log 2>&1 & done; wait; bash fin2.sh $2 "$4" > fin2_$2.log 2>&1 && touch $3.ok; }
r build3 hole hole "3 Black Hole"
r b3d post post "1 Post Market Report"
r build3 eng eng "4 Bike Engine 3D"
