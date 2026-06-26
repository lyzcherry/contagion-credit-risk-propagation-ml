import numpy as np
import pandas as pd
import networkx as nx

def generate_data(n_firms=200, seed=42):
    np.random.seed(seed)
    G = nx.erdos_renyi_graph(n_firms, 0.05, seed=seed)

    data = []
    for i in range(n_firms):
        assets = np.random.lognormal(10, 1)
        liabilities = assets * np.random.uniform(0.3, 1.2)
        leverage = liabilities / assets
        exposure = len(list(G.neighbors(i)))

        distress = 1 if (leverage > 0.9 and exposure > 3 and np.random.rand() > 0.5) else 0

        data.append([assets, liabilities, leverage, exposure, distress])

    df = pd.DataFrame(data, columns=["assets","liabilities","leverage","exposure","distress"])
    return df, G
