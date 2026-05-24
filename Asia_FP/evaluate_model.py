from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# Import from your ML model
from ml_model import texts, labels, vectorizer, model

# =====================================
# SPLIT DATASET
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.3,
    random_state=42
)

# =====================================
# TRANSFORM TEST DATA
# =====================================

X_test_vectors = vectorizer.transform(X_test)

# =====================================
# PREDICT
# =====================================

y_pred = model.predict(X_test_vectors)

# =====================================
# EVALUATION RESULTS
# =====================================

print("\n=== MACHINE LEARNING PERFORMANCE ===\n")

report = classification_report(y_test, y_pred)
accuracy = accuracy_score(y_test, y_pred)

print(report)
print(f"Overall Accuracy: {accuracy * 100:.2f}%")