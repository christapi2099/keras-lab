#!/usr/bin/env bash
# Launch JupyterLab with the "keras" conda env and its registered kernel.
#
#   ./run_lab.sh              # serve on localhost:8888
#   ./run_lab.sh --port 9999  # override the port
#
# Notes:
#   - The "keras" kernel is registered per-user via ipykernel, so it appears
#     automatically in the kernel picker.
#   - This binds to 127.0.0.1 only. To expose it on your LAN (or to Colab's
#     "Connect to local runtime"), see README.md.

set -euo pipefail

CONDA_ENV="${CONDA_ENV:-keras}"
PORT=8888
IP=127.0.0.1

while [[ $# -gt 0 ]]; do
  case "$1" in
    --port) PORT="$2"; shift 2 ;;
    --ip)   IP="$2";   shift 2 ;;
    -h|--help)
      sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'
      exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 1 ;;
  esac
done

CONDA_BASE="$HOME/anaconda3"
if [[ ! -d "$CONDA_BASE/envs/$CONDA_ENV" ]]; then
  echo "conda env '$CONDA_ENV' not found at $CONDA_BASE/envs/$CONDA_ENV" >&2
  echo "create it with:" >&2
  echo "  conda create -y -n $CONDA_ENV python=3.13" >&2
  exit 1
fi

echo "Launching JupyterLab from env '$CONDA_ENV' on http://$IP:$PORT/lab"
exec "$CONDA_BASE/envs/$CONDA_ENV/bin/jupyter" lab \
  --no-browser \
  --ip="$IP" \
  --port="$PORT" \
  --notebook-dir="${NOTEBOOK_DIR:-$PWD}"
