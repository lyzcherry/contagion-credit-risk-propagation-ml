from src.data_generator import generate_data
from src.preprocessing import preprocess
from src.baseline import train_baseline
from src.model import train_model
from src.evaluation import evaluate
from src.visualization import plot_results

def main():
    df, G = generate_data()
    X, y = preprocess(df)

    m1 = train_baseline(X, y)
    m2 = train_model(X, y)

    results = {
        "LogisticRegression": evaluate(m1, X, y),
        "RandomForest": evaluate(m2, X, y)
    }

    print(results)
    plot_results(results)

if __name__ == "__main__":
    main()
