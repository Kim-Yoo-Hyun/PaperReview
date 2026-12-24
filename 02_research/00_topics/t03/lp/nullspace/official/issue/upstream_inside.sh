#!/usr/bin/env bash
# Runs inside the container started by upstream.sh.
set -uo pipefail
mkdir -p /w && cd /w
for v in plain fixed; do
  cp -r /src /w/$v; ln -s /lp_vol/assets /w/$v/libero/libero/assets; mkdir -p /w/cfg-$v
  cat > /w/cfg-$v/config.yaml <<E
assets: /w/$v/libero/libero/assets
bddl_files: /w/$v/libero/libero/bddl_files
benchmark_root: /w/$v/libero/libero
datasets: /w/$v/libero/datasets
init_states: /w/$v/libero/libero/init_files
E
done
/opt/venv/lpo/bin/python - <<'E'
import re, textwrap
p = "/w/fixed/libero/libero/envs/env_wrapper.py"
t = open(p).read()
old = "    def set_init_state(self, init_state):\n        return self.regenerate_obs_from_state(init_state)\n"
assert t.count(old) == 1
open(p, "w").write(t.replace(old, textwrap.indent(open("/i/fix.py").read().rstrip("\n") + "\n", "    ")))
E
echo "== repository: sylvestf/LIBERO-plus $COMMIT; files changed for the fix:"
diff -rq /src /w/plain -x assets; diff -rq /src /w/fixed -x assets

# environment B
export UV_PYTHON_INSTALL_DIR=/w/python UV_CACHE_DIR=/w/cache CMAKE_POLICY_VERSION_MINIMUM=3.5
{ uv venv /w/venvB --python 3.8 --seed && VIRTUAL_ENV=/w/venvB uv pip install --index-strategy unsafe-best-match \
    --extra-index-url https://download.pytorch.org/whl/cpu -r /src/requirements.txt -r /src/extra_requirements.txt "torch==1.11.0+cpu"; } > /w/install.log 2>&1
RC=$?; echo "== environment B install rc=$RC"; [ $RC = 0 ] || tail -25 /w/install.log

run() { # <env> <python> <plain|fixed> <name> <script> [args]
  local e=$1 py=$2 v=$3 n=$4; shift 4
  PYTHONPATH=/w/$v LIBERO_CONFIG_PATH=/w/cfg-$v "$py" "$@" > /w/$e-$v-$n.log 2>&1; echo "$?" > /w/$e-$v-$n.rc; }
one() { # one environment, all checks
  local e=$1 py=$2
  run $e $py plain ver /i/versions.py
  run $e $py plain repro /i/repro.py & run $e $py fixed repro /i/repro.py &
  run $e $py plain suites /i/check_suites.py orig /w/$e-orig.npz & run $e $py fixed suites /i/check_suites.py orig /w/$e-fix.npz &
  run $e $py plain states /i/check_states.py & run $e $py plain scene /i/check_scene.py /w/$e-scene-plain.npz & run $e $py fixed scene /i/check_scene.py /w/$e-scene-fixed.npz &
  wait; }
# torch >= 2.6 refuses the init files with the repository's torch.load call; the variable restores the old default without a code change
run A0 /opt/venv/lpo/bin/python plain repro /i/repro.py
TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 one A /opt/venv/lpo/bin/python &
[ $RC = 0 ] && one B /w/venvB/bin/python &
wait
echo "== A without TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD: rc $(cat /w/A0-plain-repro.rc)"; grep -E "^(_pickle|RuntimeError|.*UnpicklingError)" /w/A0-plain-repro.log | cut -c1-160 | head -2
for e in A B; do
  [ -e /w/$e-plain-ver.log ] || continue
  echo; echo "######## environment $e"; grep "^V " /w/$e-plain-ver.log
  for v in plain fixed; do echo "== repro.py, $v (rc $(cat /w/$e-$v-repro.rc))"; grep -E "^(Mounted|after)" /w/$e-$v-repro.log; done
  for v in plain fixed; do echo "== two Robot tasks per suite, $v (rc $(cat /w/$e-$v-suites.rc))"; grep "^R " /w/$e-$v-suites.log; done
  echo "== saved states of all Robot tasks (rc $(cat /w/$e-plain-states.rc))"; grep "^A " /w/$e-plain-states.log
  for v in plain fixed; do echo "== objects after 10 no-op steps, $v (rc $(cat /w/$e-$v-scene.rc))"; grep "^B " /w/$e-$v-scene.log; done
  for f in /w/$e-*.rc; do [ "$(cat $f)" = 0 ] || { echo "NONZERO $(cat $f) ${f%.rc}"; grep -vE "task orders|^[RVB] " ${f%.rc}.log | tail -12 | cut -c1-300; }; done
done
echo; echo "== objects after 10 no-op steps: environment A against B, with the fix"; /opt/venv/lpo/bin/python /i/check_scene.py /w/A-scene-fixed.npz /w/B-scene-fixed.npz
exit 0
