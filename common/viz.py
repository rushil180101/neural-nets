from graphviz import Digraph
from typing import Any, Tuple


def trace(root: Any) -> Tuple[set, set]:
    nodes = set()
    edges = set()

    def build(v: Any) -> None:
        if v not in nodes:
            nodes.add(v)
            for child in v.prev:
                edges.add((child, v))
                build(child)

    build(root)
    return nodes, edges


def draw_dot(root: Any) -> Any:
    dot = Digraph(
        format="svg",
        graph_attr={"rankdir": "LR"},
    )
    nodes, edges = trace(root)
    for n in nodes:
        uid = str(id(n))
        label = f"{n.data:.2f} | grad={n.grad:.2f}"
        if len(n.label):
            label = f"{n.label} | " + label
        dot.node(
            name=uid,
            label=label,
            shape="record",
        )
        if n.operation:
            dot.node(name=uid + n.operation, label=n.operation)
            dot.edge(uid + n.operation, uid)
    for n1, n2 in edges:
        dot.edge(str(id(n1)), str(id(n2)) + n2.operation)
    return dot
