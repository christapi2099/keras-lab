# Keras lab

Local authoring + Colab GPU training for Keras 3.

## Environments

| Where | Python | TensorFlow | Keras | Backend |
|---|---|---|---|---|
| Local (`conda`) | 3.13.18 | 2.22.0 | 3.16.0 | `tensorflow` |
| Google Colab | 3.13.x | 2.21.0 | 3.13.x | `tensorflow` |

Keras 3.x is API-stable within the 3.x line, so notebooks in this repo run on
both without edits. Colab's `google.colab` and Drive cells degrade gracefully
when run locally.

## Local setup (already done on this machine)

```bash
conda activate keras
jupyter lab
```

The `keras` env lives at `~/anaconda3/envs/keras` and is registered as a
Jupyter kernel named **Python (keras)**.

To rebuild it from scratch:

```bash
conda create -y -n keras python=3.13
conda activate keras
pip install "tensorflow==2.22.0" "keras==3.16.0" jupyterlab ipykernel matplotlib pandas numpy
python -m ipykernel install --user --name keras --display-name "Python (keras)"
```

## Notebooks

| File | What it does |
|---|---|
| `00_keras_smoke_test.ipynb` | Prints versions, backend, visible devices; proves TF computes |
| `01_first_model.ipynb` | Build → compile → fit → save `.keras` → reload → predict → plot loss |
| `02_colab_gpu.ipynb` | Colab T4 GPU setup, Drive persistence, GPU training |

## Running on Colab

1. **Runtime → Change runtime type → Hardware accelerator → T4 GPU → Save**
2. Open the notebook: **File → Open notebook → GitHub** → `christapi2099/keras-lab`
3. Run the cells top to bottom

Colab ships TensorFlow and Keras already installed — **do not** `pip install
tensorflow` there, it can break the CUDA setup.

### Gotchas

- A GPU session burns quota **even while you are only reading**. Switch back to
  CPU (Runtime → Change runtime type → None) when not training.
- The free tier publishes no hourly limit, but you will eventually hit
  *"You cannot currently connect to a GPU due to usage limits"*. It returns
  after hours to days.
- Max 12 hours per session; idle sessions disconnect.
- Free tier offers **T4 (16 GB)** only.

### Second GPU pool: Kaggle

More predictable than Colab — **~30 GPU hours/week**, **T4 ×2** (the P100 was
retired 15 Sep 2026), resets **Saturday 00:00 UTC**, requires phone
verification, 12 h sessions. Same trap: quota burns while a session is open.

## Local GPU (optional, currently disabled)

This machine has an NVIDIA T600 Mobile (Turing, 4 GB). The driver is installed
but the kernel module is not loaded:

```bash
sudo modprobe nvidia     # or reboot
nvidia-smi               # must show the T600
```

Then TF should see it. Note the T600 has only 4 GB VRAM — the Colab T4 (16 GB)
is a better training target for real workloads.

## Regenerating the notebooks

The `.ipynb` files are generated from `build_notebooks.py` (keeps them
consistent and diff-friendly):

```bash
conda activate keras
python build_notebooks.py
```

Execute all notebooks headlessly to verify:

```bash
python exec_notebooks.py
```
