import pandas as pd
from src.graph.build_graph import build_association_graph


def test_build_graph_basic():
    df = pd.DataFrame(
        {
            "tm1": ["B", "A"],
            "tm2": ["C", None],
        },
        index=["A", "B"],
    )
    G = build_association_graph(df, teammate_cols=["tm1", "tm2"])
    assert G.number_of_nodes() >= 3
    assert G.has_edge("A", "B")
