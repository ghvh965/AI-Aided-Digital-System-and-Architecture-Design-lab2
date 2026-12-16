#!/bin/bash
# Runs all hidden/exotic parameter cases on the node with Xcelium.
# Usage: bash run_cases.sh   (from ~/vfy_hidden22)
# Columns: name IN_H IN_W IN_C OUT_C K_H K_W STRIDE PAD bp
set -u
source /etc/profile.d/eda.sh >/dev/null 2>&1
cd "$HOME/vfy_hidden22" || exit 1
mkdir -p cases logs

CASES="
a_1x1x1 1 1 1 1 1 1 1 0 0
b_1d_row 1 4 1 1 1 3 1 0 0
c_stride3 3 3 1 1 2 2 3 0 0
d_pad2_outc2 2 2 1 2 1 1 1 2 0
e_moderate 4 4 2 2 3 3 1 1 0
f_tall_kernel 3 2 4 1 3 1 2 1 0
g_outc3 2 3 1 3 2 2 1 0 0
e_moderate_bp 4 4 2 2 3 3 1 1 1
"

while read -r name inh inw inc outc kh kw stride pad bp; do
    [ -z "$name" ] && continue
    d="cases/$name"
    mkdir -p "$d"
    printf '../../conv_accel.v\n../../tb_hidden.sv\n' > "$d/files.f"
    args=""
    if [ "$bp" = "1" ]; then args="+bp"; fi
    (
        cd "$d" || exit 1
        rm -rf xcelium.d run.log
        xrun -64bit -sv -top tb_hidden \
            -define P_IN_H=$inh -define P_IN_W=$inw -define P_IN_C=$inc \
            -define P_OUT_C=$outc -define P_K_H=$kh -define P_K_W=$kw \
            -define P_STRIDE=$stride -define P_PAD=$pad \
            -f files.f $args -l run.log >/dev/null 2>&1
        rc=$?
        cp -f run.log "../../logs/$name.log"
        echo "$name rc=$rc"
    )
done <<< "$CASES"
