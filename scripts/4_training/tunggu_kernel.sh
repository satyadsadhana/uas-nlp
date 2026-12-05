#!/bin/bash
# tunggu sampai semua kernel yang disebut selesai (complete/error/cancel)
while true; do
  semua=1
  for k in "$@"; do
    s=$(kaggle kernels status "iwayansatya/$k" 2>&1 | tail -1)
    echo "$(date +%H:%M) $k: $s"
    case "$s" in *COMPLETE*|*ERROR*|*CANCEL*|*complete*|*error*|*cancel*) ;; *) semua=0;; esac
  done
  [ $semua = 1 ] && break
  sleep 60
done
