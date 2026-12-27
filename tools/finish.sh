#!/bin/sh
# Final look for one silent clip: soft bloom, a light vignette, fine grain. Bloom fades out inside large bright areas (paper), so dark ink on them stays dark.
# How far it fades is taken from the brightest of the three colours and applied to all three alike; fading each by itself gave gold a green edge and ink a purple tint.
# The bloom is worked out at half and quarter size and only enlarged at the end: the same picture, much faster.
#   tools/finish.sh raw.mp4 out.mp4 [crf]
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]format=gbrp,split[a][x];[x]scale=iw/2:ih/2:flags=area,split[b][y];\
[b]curves=all='0/0 0.35/0 1/1',gblur=sigma=4.5,split[p][q];[q]extractplanes=r+g+b[qr][qg][qb];[qr][qg]blend=all_mode=lighten[qm];[qm][qb]blend=all_mode=lighten,lut=y='255*if(lte(val,51),1,if(lte(val,76.5),1-(val-51)/25.5*0.3333,if(lte(val,114.75),0.6667*(114.75-val)/38.25,0)))',split=3[m1][m2][m3];[m1][m2][m3]mergeplanes=0x001020:gbrp[m];[p][m]blend=all_mode=multiply,lutrgb=r=val*0.55:g=val*0.55:b=val*0.55[b1];\
[y]curves=all='0/0 0.45/0 1/1',scale=iw/2:ih/2:flags=area,gblur=sigma=9,split[s][t];[t]extractplanes=r+g+b[tr][tg][tb];[tr][tg]blend=all_mode=lighten[tm];[tm][tb]blend=all_mode=lighten,lut=y='255*if(lte(val,51),1,if(lte(val,76.5),1-(val-51)/25.5*0.3333,if(lte(val,114.75),0.6667*(114.75-val)/38.25,0)))',split=3[n1][n2][n3];[n1][n2][n3]mergeplanes=0x001020:gbrp[n];[s][n]blend=all_mode=multiply,scale=iw*2:ih*2:flags=bicubic,lutrgb=r=val*0.5:g=val*0.5:b=val*0.5[c1];\
[b1][c1]blend=all_mode=screen,scale=iw*2:ih*2:flags=bicubic[g];[a][g]blend=all_mode=screen,vignette=PI/11,noise=alls=2:allf=t,format=yuv420p[v]" \
 -map "[v]" -c:v libx264 -preset veryfast -crf "${3:-18}" -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$2"
