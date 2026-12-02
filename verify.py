"""Execute every notebook cell in a fresh kernel and save outputs."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient
root = Path(__file__).resolve().parent
path = root / "science_of_networking.ipynb"
nb = nbformat.read(path, as_version=4)
nbformat.validate(nb)
NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata":{"path":str(root)}}).execute()
nbformat.write(nb, path)
print("Notebook executed and validated; outputs saved.")
