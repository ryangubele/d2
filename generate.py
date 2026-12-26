from pathlib import Path


def diagram(layers, templated):
    style = (
        "{shape: rectangle; style: {fill: lightblue; stroke: blue; "
        "opacity: 0.9; border-radius: 3; stroke-width: 2}}"
    )
    top = "vars: {card: " + style + "}\n" if templated else ""
    item = "${card}" if templated else style
    lines = [top + "layers: {"]
    for j in range(layers):
        lines.append(f"  view{j}: {{")
        lines.extend(f"    item{i}: {item}" for i in range(100))
        lines.append("  }")
    lines.append("}")
    return "\n".join(lines) + "\n"


for count in (16, 17):
    for shared in (True, False):
        form = "template" if shared else "inline"
        path = Path(f"views-{count}-{form}.d2")
        path.write_bytes(diagram(count, shared).encode("utf-8"))
