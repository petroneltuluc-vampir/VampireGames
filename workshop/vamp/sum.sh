for n in "$@"; do echo "== $n"; grep PAGEERR n$n; grep "^>" n$n | tail -4; grep "^time\|^films\|^tasks\|^deaths\|STUCK\|^hideout" n$n | cut -c1-420; done
