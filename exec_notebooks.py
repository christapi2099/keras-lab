import glob
import os

import nbformat
from nbclient import NotebookClient

HERE = os.path.dirname(os.path.abspath(__file__))

for path in sorted(glob.glob(os.path.join(HERE, "*.ipynb"))):
    name = os.path.basename(path)
    nb = nbformat.read(path, as_version=4)
    client = NotebookClient(
        nb,
        timeout=600,
        kernel_name="keras",
        resources={"metadata": {"path": HERE}},
    )
    try:
        client.execute()
    except Exception as exc:
        print(f"FAILED {name}: {type(exc).__name__}: {exc}")
        continue

    outputs = []
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        for out in cell.get("outputs", []):
            if out.output_type == "stream":
                outputs.append(out.text.strip())
            elif out.output_type == "error":
                outputs.append("ERROR " + out.ename + ": " + out.evalue)

    print(f"EXECUTED OK  {name}")
    for text in outputs:
        print("   |", text.replace("\n", "\n   | "))
    print()
