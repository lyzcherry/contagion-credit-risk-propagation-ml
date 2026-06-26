from sklearn.metrics import accuracy_score, f1_score, roc_auc_score

def evaluate(model, X, y):
    pred = model.predict(X)
    prob = model.predict_proba(X)[:,1]
    return {
        "accuracy": accuracy_score(y, pred),
        "f1": f1_score(y, pred),
        "auc": roc_auc_score(y, prob)
    }
