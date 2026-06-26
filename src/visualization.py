import matplotlib.pyplot as plt

def plot_results(results):
    names = list(results.keys())
    aucs = [results[n]["auc"] for n in names]

    plt.bar(names, aucs)
    plt.title("Model Comparison (AUC)")
    plt.ylabel("AUC")
    plt.show()
