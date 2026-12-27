#!/bin/bash
# Uso: ./fazer.sh fala.mp3 "duracoes" "14-nome-do-episodio"   (gera ../videos/NOME.mp4 e folha.jpg)
set -e; cd "$(dirname "$0")"
curl -s -o /dev/null localhost:8124/ep.html || { setsid python3 -m http.server 8124 >/dev/null 2>&1 & sleep 1; }
node --check novo.js; rm -f vo.json; python3 er.py lines; python3 vozes.py "$1" "$2"; python3 er.py score; python3 mix.py; python3 er.py r novo
ffmpeg -v error -y -i v_novo.mp4 -i a_novo.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "../videos/$3.mp4"
ffmpeg -v error -y -i "../videos/$3.mp4" -vf "fps=0.8,scale=200:-2,tile=9x4" -frames:v 1 folha.jpg
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "../videos/$3.mp4"
