#!/bin/bash
# usage: ./render.sh NN   -> reels/reel-NN.mp4   (run tts.py and audio.py in stories/NN first)
set -e
cd "$(dirname "$0")"; ROOT=$PWD; N=$1; cd stories/$N; rm -f sc_*.mp4 l.txt
python3 film.py 1 2 3 4 & A=$!; python3 film.py 5 6 7 8 9 & B=$!; wait $A; wait $B
for i in 1 2 3 4 5 6 7 8 9; do echo "file sc_$i.mp4" >> l.txt; done
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$ROOT/reels/reel-$N.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv "$ROOT/reels/reel-$N.mp4"
