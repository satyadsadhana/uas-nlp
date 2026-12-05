#!/bin/bash
# unduh metadata penulis: arXiv (satu permintaan, ulangi bila 429) dan bib ACL Anthology
cd "$(dirname "$0")"
IDS="2305.14314,2504.05747,2309.11674,2401.06468,2402.17733,2304.04675,2402.15061,2205.15960,2106.09685,2010.11934,2505.09388,2503.19786,2302.09210,2407.21783,2406.10118,2401.08417,2502.17882,2502.07346,2305.11206,2310.10482,2303.16104,2302.14520,2404.06138,2104.08200,2209.06243,1606.07947"
for t in 1 2 3 4 5 6; do
  c=$(curl -s -m 60 -L -o arxiv.xml -w "%{http_code}" "https://export.arxiv.org/api/query?id_list=$IDS&max_results=40")
  echo "arxiv try $t -> $c"; [ "$c" = "200" ] && break; sleep 45
done
for k in 2022.wmt-1.52 2017.wmt-4.770 W17-4770 W18-6319 2024.acl-long.796 2024.findings-naacl.176 2023.eacl-main.57 2021.emnlp-main.699 2024.wmt-1.1 2023.wmt-1.51 2024.tacl-1.54 2023.tacl-1.85 2024.emnlp-main.296 2023.eamt-1.19 W04-3250 P02-1040 2021.naacl-main.41 D16-1139; do
  curl -s -m 30 -L -o "bib_$k.bib" "https://aclanthology.org/$k.bib"; sleep 1
done
echo selesai
