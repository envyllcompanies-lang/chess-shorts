for n in ${@:-king knight bishop london opera queen rook pawn}; do python3 make.py games/teach_$n.json > out/r_$n.log 2>&1 && python3 cover.py $n && python3 cover.py finish $n; done
