from __future__ import annotations
import networkx as nx
from typing import Iterable
from src.standards.obligations import Obligation, Control, ControlGraphExport

def build_control_graph(obligations: Iterable[Obligation], controls: Iterable[Control]) -> nx.DiGraph:
    g = nx.DiGraph()
    for o in obligations:
        g.add_node(f"obl:{o.id}", kind="obligation", text=o.text)
    for c in controls:
        g.add_node(f"ctl:{c.id}", kind="control", title=c.title, category=c.category)
    # naive link: every control derives from obligations with close IDs (simple demo)
    for o in obligations:
        for c in controls:
            if o.id.split(".")[0] in c.id:
                g.add_edge(f"obl:{o.id}", f"ctl:{c.id}", relation="derives")
    return g

def export_graph(g: nx.DiGraph) -> ControlGraphExport:
    nodes = [{"id": n, **g.nodes[n]} for n in g.nodes()]
    edges = [{"source": u, "target": v, **g.edges[u, v]} for u, v in g.edges()]
    return ControlGraphExport(nodes=nodes, edges=edges)
