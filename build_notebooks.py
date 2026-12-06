#!/usr/bin/env python
"""Build the keras-lab notebooks as real .ipynb files (nbformat v4)."""

import os
import sys

import nbformat as nbf

HERE = os.path.dirname(os.path.abspath(__file__))

VERIFY_CELLS = [
    (
        nbf.v4.new_markdown_cell(
            "# 00 — Environment smoke test\n\n"
            "Checks that the stack is alive before doing any real work.\n\n"
            "| Item | Expected |\n|---|---|\n"
            "| Python | 3.13.x |\n"
            "| TensorFlow | 2.22.0 |\n"
            "| Keras | 3.16.0 |\n"
            "| Keras backend | `tensorflow` |\n\n"
            "> On Colab the versions differ slightly (TF 2.21 / Keras 3.13.x). "
            "That is fine — Keras 3.x is API-stable within the 3.x line.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "import os\n"
            "os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # silence TF start-up banner\n"
            "\n"
            "import sys\n"
            "import tensorflow as tf\n"
            "import keras\n"
            "import numpy as np\n"
            "\n"
            "print('Python    ', sys.version.split()[0])\n"
            "print('tensorflow', tf.__version__)\n"
            "print('keras     ', keras.__version__)\n"
            "print('numpy     ', np.__version__)\n"
            "print('backend   ', keras.backend.backend())\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell(
            "## Hardware\n"
            "`GPUs` is empty on a CPU-only machine. On Colab with a **T4 GPU** "
            "runtime this shows a `PhysicalDevice` entry instead.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "print('GPUs', tf.config.list_physical_devices('GPU'))\n"
            "print('CPUs', tf.config.list_physical_devices('CPU'))\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell(
            "## TensorFlow can actually compute\n\n"
            "A 2x3 tensor of ones sums to 6.0.\n"
        )
    ),
    (
        nbf.v4.new_code_cell("print('a sum', float(tf.reduce_sum(tf.ones((2, 3)))))\n")
    ),
]

FIRST_MODEL_CELLS = [
    (
        nbf.v4.new_markdown_cell(
            "# 01 — Your first Keras model\n\n"
            "A tiny regression network on synthetic data, end to end:\n"
            "build -> compile -> fit -> save -> reload -> predict.\n\n"
            "Keras 3 API notes:\n"
            "- `import keras`, **not** `tf.keras` (they are the same library in TF 2.16+, "
            "but `keras` is the explicit multi-backend path).\n"
            "- Models save with the `.keras` extension (the Keras 3 native format).\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "import numpy as np\n"
            "import keras\n"
            "\n"
            "rng = np.random.default_rng(42)\n"
            "X = rng.normal(size=(512, 8)).astype('float32')\n"
            "y = (X[:, 0] * 2.0 + X[:, 1] - 0.5).astype('float32')\n"
            "\n"
            "print('X', X.shape, ' y', y.shape)\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell("## Build\n")
    ),
    (
        nbf.v4.new_code_cell(
            "model = keras.Sequential([\n"
            "    keras.layers.Input(shape=(8,)),\n"
            "    keras.layers.Dense(16, activation='relu'),\n"
            "    keras.layers.Dense(1),\n"
            "])\n"
            "model.summary()\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell("## Compile and fit\n")
    ),
    (
        nbf.v4.new_code_cell(
            "model.compile(optimizer='adam', loss='mse')\n"
            "history = model.fit(X, y, epochs=20, batch_size=32, verbose=0)\n"
            "\n"
            "print('first loss', round(float(history.history['loss'][0]), 4))\n"
            "print('last  loss', round(float(history.history['loss'][-1]), 4))\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell(
            "## Save, reload, predict\n\n"
            "The `.keras` file is a zip archive containing the model config, "
            "weights and any custom objects.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "import os\n"
            "\n"
            "os.makedirs('models', exist_ok=True)\n"
            "model.save('models/first_model.keras')\n"
            "\n"
            "reloaded = keras.models.load_model('models/first_model.keras')\n"
            "preds = reloaded.predict(X[:4], verbose=0)\n"
            "\n"
            "print('file size ', os.path.getsize('models/first_model.keras'), 'bytes')\n"
            "print('predicted ', [round(float(p), 4) for p in preds.flatten()])\n"
            "print('actual    ', [round(float(v), 4) for v in y[:4]])\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell(
            "## Plot the loss curve\n\n"
            "The `history` object carries per-epoch metrics.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "import matplotlib.pyplot as plt\n"
            "\n"
            "plt.plot(history.history['loss'])\n"
            "plt.title('Training loss')\n"
            "plt.xlabel('epoch')\n"
            "plt.ylabel('MSE')\n"
            "plt.grid(alpha=0.3)\n"
            "plt.show()\n"
        )
    ),
]

COLAB_CELLS = [
    (
        nbf.v4.new_markdown_cell(
            "# 02 — Running on Colab (free T4 GPU)\n\n"
            "Colab ships TensorFlow and Keras **already installed** — do not "
            "`pip install tensorflow` there, it can break the CUDA setup.\n\n"
            "## Setup steps\n"
            "1. **Runtime → Change runtime type → Hardware accelerator → T4 GPU → Save**\n"
            "2. Run the check cell below\n"
            "3. Verify you actually got a GPU with `!nvidia-smi`\n\n"
            "## Gotchas\n"
            "- **A GPU session burns quota even while you read.** Switch back to "
            "CPU (Runtime → Change runtime type → None) when you are not training.\n"
            "- Free tier has no published hourly limit, but you *will* hit "
            "\"You cannot currently connect to a GPU due to usage limits\" at some point. "
            "It comes back after hours to days.\n"
            "- Max 12 hours per session; idle sessions get disconnected.\n"
            "- **Kaggle is the more predictable second pool**: ~30 GPU hours/week "
            "(T4 x2, since the P100 was retired 15 Sep 2026), resets Saturday 00:00 UTC, "
            "needs phone verification.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "# In Colab only. On a local machine this cell just reports that.\n"
            "import subprocess\n"
            "\n"
            "try:\n"
            "    out = subprocess.run(\n"
            "        ['nvidia-smi'], capture_output=True, text=True, timeout=30\n"
            "    )\n"
            "    print(out.stdout or out.stderr)\n"
            "except FileNotFoundError:\n"
            "    print('nvidia-smi not found (normal on a laptop).')\n"
            "except Exception as exc:\n"
            "    print('Could not query nvidia-smi:', exc)\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell("## Confirm TensorFlow sees the GPU\n")
    ),
    (
        nbf.v4.new_code_cell(
            "import tensorflow as tf\n"
            "import keras\n"
            "\n"
            "print('tensorflow', tf.__version__)\n"
            "print('keras     ', keras.__version__)\n"
            "print('GPUs      ', tf.config.list_physical_devices('GPU'))\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell(
            "## Training on the GPU\n\n"
            "Same code as `01` — Keras 3 picks up the GPU automatically via the "
            "TensorFlow backend.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "import numpy as np\n"
            "import keras\n"
            "\n"
            "rng = np.random.default_rng(42)\n"
            "X = rng.normal(size=(4096, 16)).astype('float32')\n"
            "y = (X[:, 0] * 2.0 + X[:, 1] - 0.5).astype('float32')\n"
            "\n"
            "model = keras.Sequential([\n"
            "    keras.layers.Input(shape=(16,)),\n"
            "    keras.layers.Dense(64, activation='relu'),\n"
            "    keras.layers.Dense(64, activation='relu'),\n"
            "    keras.layers.Dense(1),\n"
            "])\n"
            "model.compile(optimizer='adam', loss='mse')\n"
            "history = model.fit(X, y, epochs=50, batch_size=64, verbose=0)\n"
            "\n"
            "print('final loss', round(float(history.history['loss'][-1]), 6))\n"
        )
    ),
    (
        nbf.v4.new_markdown_cell(
            "## Persist datasets and models to Drive\n\n"
            "Colab's local filesystem is wiped when the runtime disconnects. "
            "Mount Drive to keep data and saved models.\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "try:\n"
            "    from google.colab import drive\n"
            "\n"
            "    drive.mount('/content/drive')\n"
            "    SAVE_DIR = '/content/drive/MyDrive/keras-lab/models'\n"
            "    print('Drive mounted ->', SAVE_DIR)\n"
            "except ImportError:\n"
            "    # Not running on Colab: fall back to a local directory.\n"
            "    import os\n"
            "\n"
            "    SAVE_DIR = os.path.abspath('models')\n"
            "    os.makedirs(SAVE_DIR, exist_ok=True)\n"
            "    print('Not on Colab -> saving locally to', SAVE_DIR)\n"
        )
    ),
    (
        nbf.v4.new_code_cell(
            "import os\n"
            "\n"
            "model.save(os.path.join(SAVE_DIR, 'gpu_model.keras'))\n"
            "print('saved', os.path.join(SAVE_DIR, 'gpu_model.keras'))\n"
        )
    ),
]


def write_notebook(filename, cells):
    nb = nbf.v4.new_notebook()
    nb.cells = cells
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python (keras)",
            "language": "python",
            "name": "keras",
        },
        "language_info": {"name": "python", "version": "3.13"},
    }
    path = os.path.join(HERE, filename)
    with open(path, "w", encoding="utf-8") as fh:
        nbf.write(nb, fh)
    print("wrote", path)


if __name__ == "__main__":
    write_notebook("00_keras_smoke_test.ipynb", VERIFY_CELLS)
    write_notebook("01_first_model.ipynb", FIRST_MODEL_CELLS)
    write_notebook("02_colab_gpu.ipynb", COLAB_CELLS)
    sys.exit(0)
