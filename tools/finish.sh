#!/bin/sh
# Final look for one silent clip: soft bloom, a light vignette, fine grain. Bloom fades out inside large bright areas (paper), so dark ink on them stays dark.
#   tools/finish.sh raw.mp4 out.mp4 [crf]
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]format=gbrp,split=3[a][b][c];\
[b]curves=all='0/0 0.35/0 1/1',scale=iw/2:ih/2,gblur=sigma=4.5,scale=iw*2:ih*2,curves=all='0/0 0.2/0.2 0.3/0.2 0.45/0 1/0'[b1];\
[c]curves=all='0/0 0.45/0 1/1',scale=iw/4:ih/4,gblur=sigma=9,scale=iw*4:ih*4:flags=bicubic,curves=all='0/0 0.2/0.2 0.3/0.2 0.45/0 1/0'[c1];\
[a][b1]blend=all_mode=screen:all_opacity=0.55[d];[d][c1]blend=all_mode=screen:all_opacity=0.5,vignette=PI/11,noise=alls=2:allf=t,format=yuv420p[v]" \
 -map "[v]" -c:v libx264 -preset veryfast -crf "${3:-18}" -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$2"
