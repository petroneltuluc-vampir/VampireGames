#!/bin/bash
# enc.sh <real|comic> [crf vp9] [crf h264]: the finished pictures as a film, in both kinds that phones understand
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; k=$1; [ $k = real ] && { D=$S/film/f/out; N=vampire-film; R=24; I="-framerate 24 -i $D/%04d.png"; } || { D=$S/film/f/ko_n; N=vampire-film-comic; R=12; I="-framerate 12 -i $D/%04d.png"; }
V=${2:-34}; H=${3:-25}; O=$S/dev; T=$S/film/f/enc_$k; mkdir -p $T; cd $T; C="-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"; F="-vf scale=out_color_matrix=bt709:out_range=tv"
vp() { ffmpeg -v error -y $I $F $C -c:v libvpx-vp9 -b:v 0 -crf $V -row-mt 1 -threads 2 -g $((R*4)) -auto-alt-ref 1 -lag-in-frames 25 -deadline good "$@"; }
vp -cpu-used 4 -pass 1 -passlogfile $T/p -an -f null /dev/null && vp -cpu-used 1 -pass 2 -passlogfile $T/p -an $O/$N.webm
ffmpeg -v error -y $I $F $C -c:v libx264 -preset slower -crf $H -profile:v high -level 4.0 -g $((R*4)) -threads 2 -movflags +faststart -an $O/$N.mp4
ls -la $O/$N.webm $O/$N.mp4 | awk '{print $5,$9}'; for e in webm mp4; do ffprobe -v error -count_frames -select_streams v -show_entries stream=codec_name,width,height,nb_read_frames,r_frame_rate -of csv=p=0 $O/$N.$e; done
