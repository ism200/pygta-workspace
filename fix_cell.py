import json
import pathlib

nb = pathlib.Path(
    r"c:\src\pygta-workspace\AnnaCalabritto\20260502col0_kolhcII17_36_opcl_target_LHCII.ipynb"
)
data = json.loads(nb.read_text(encoding="utf-8"))

for cell in data["cells"]:
    src = "".join(cell.get("source", []))
    if "Node species labels" in src and cell["cell_type"] == "code":
        new_last = (
            "from IPython.display import HTML; display(HTML(_node_labels.to_html(index=False)))\n"
        )
        cell["source"][-1] = new_last
        print("patched")
        break

nb.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
