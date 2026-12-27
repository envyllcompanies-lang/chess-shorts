for n in "$@"; do if [ -f games/$n.json ]; then G=games/$n.json; else G=games/teach_$n.json; fi
python3 make.py $G > out/r_$n.log 2>&1 && python3 cover.py $n && python3 cover.py finish $n; done
