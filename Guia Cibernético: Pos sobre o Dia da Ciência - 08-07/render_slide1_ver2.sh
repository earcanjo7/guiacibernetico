#!/usr/bin/env bash
set -euo pipefail

workdir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$workdir"

logo_tmp="/tmp/guia_cibernetico_slide1_logo.png"
gradient_tmp="/tmp/guia_cibernetico_slide1_gradient.png"
output_tmp="/tmp/guia_cibernetico_slide1_ver2_render.png"

magick slide1-ver2.png -crop 92x92+77+61 +repage "$logo_tmp"
magick -size 1080x1350 gradient:none-"rgba(0,4,12,0.92)" "$gradient_tmp"

magick guia_cibernetico_slide1_sem_texto_1080x1350.jpg \
  "$gradient_tmp" -compose over -composite \
  -fill "rgba(0,7,18,0.18)" -draw "rectangle 0,0 1080,1350" \
  "$logo_tmp" -geometry +77+61 -compose over -composite \
  -font DejaVu-Sans-Bold \
  -fill "#39c7ff" -pointsize 40 -annotate +195+105 "GUIA" \
  -fill "#ffffff" -pointsize 40 -annotate +320+105 "CIBERNÉTICO" \
  -font DejaVu-Sans \
  -fill "#d8e2ee" -pointsize 22 -annotate +196+140 "Segurança digital em linguagem simples" \
  -fill "rgba(5,49,78,0.92)" -stroke "#168fc0" -strokewidth 1 \
  -draw "roundrectangle 306,648 774,697 24,24" \
  -stroke none -font DejaVu-Sans-Bold -fill "#bfeeff" -pointsize 23 \
  -gravity North -annotate +0+663 "SÓ ISSO JÁ EVITA 90% DOS GOLPES" \
  -font DejaVu-Sans-Bold -fill "#f3f8ff" -pointsize 65 \
  -gravity North -annotate +0+728 "Não caia no clique." \
  -fill "#36c5ff" -pointsize 54 \
  -gravity North -annotate +0+815 "Investigue como um cientista." \
  -fill "rgba(3,12,28,0.82)" -stroke "#146890" -strokewidth 1 \
  -draw "roundrectangle 73,996 1007,1126 20,20" \
  -stroke none -font DejaVu-Sans-Bold -pointsize 26 -fill "#e8f1ff" \
  -gravity Northwest -annotate +241+1056 "Arraste e descubra as " \
  -fill "#ffd11a" -annotate +574+1056 "4 perguntas" \
  -fill "#e8f1ff" -annotate +772+1056 " que o" \
  -gravity North -annotate +0+1093 "golpista não quer que você faça →" \
  -fill "rgba(3,12,28,0.74)" -stroke "#1d3447" -strokewidth 1 \
  -draw "roundrectangle 73,1141 1007,1212 15,15" \
  -stroke none -font DejaVu-Sans -pointsize 26 -fill "#dbe5ef" \
  -gravity North -annotate +0+1168 "08 de julho — Dia Nacional da Ciência" \
  -font DejaVu-Sans-Bold -fill "#33c7ff" -pointsize 28 \
  -gravity Northwest -annotate +74+1280 "@guiacibernetico" \
  -font DejaVu-Sans -fill "#dbe5ef" -pointsize 24 \
  -gravity North -annotate +0+1280 "1/9" \
  -fill "#39c7ff" -draw "roundrectangle 839,1244 1007,1298 27,27" \
  -font DejaVu-Sans-Bold -fill "#00121f" -pointsize 26 \
  -gravity Northwest -annotate +863+1279 "arraste →" \
  "$output_tmp"

mv "$output_tmp" slide1-ver2.png
