import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from imblearn.over_sampling import SMOTE
import warnings
warnings.filterwarnings('ignore')

# ----------------------------
# 1. Đọc dữ liệu
# ----------------------------
data = pd.read_csv('UNSWNB15.csv', low_memory=False)

X = data.drop(['label', 'attack_cat', 'is_dos'], axis=1)
y = data['is_dos']

# ----------------------------
# 2. Cân bằng dữ liệu bằng SMOTE
# ----------------------------
smote = SMOTE(random_state=42)
X_balanced, y_balanced = smote.fit_resample(X, y)

# ----------------------------
# 3. Khởi tạo RandomForest
# ----------------------------
rf = RandomForestClassifier(
    random_state=42,
    n_estimators=50,
    max_depth=10,
    n_jobs=1
)

# ----------------------------
# 4. Hàm tính metric
# ----------------------------
def evaluate_metrics(model, X, y):
    metrics = {}
    metrics['F1'] = np.mean(cross_val_score(model, X, y, cv=3, scoring='f1', n_jobs=1))
    metrics['Accuracy'] = np.mean(cross_val_score(model, X, y, cv=3, scoring='accuracy', n_jobs=1))
    metrics['Precision'] = np.mean(cross_val_score(model, X, y, cv=3, scoring='precision', n_jobs=1))
    metrics['Recall'] = np.mean(cross_val_score(model, X, y, cv=3, scoring='recall', n_jobs=1))
    return metrics

# ----------------------------
# 5. Tính metric với tất cả thuộc tính
# ----------------------------
metrics_full = evaluate_metrics(rf, X_balanced, y_balanced)
selected_features = X.columns.tolist()
current_features = selected_features.copy()
metrics_current = metrics_full.copy()

rf.fit(X_balanced, y_balanced)
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': rf.feature_importances_
}).sort_values(by='importance', ascending=False)

# ----------------------------
# 6. Lưu kết quả ban đầu
# ----------------------------
with open('feature_selection_results.txt', 'w') as f:
    f.write("Feature Selection for DoS Detection (Multiple Metrics)\n")
    f.write("====================================================\n\n")
    f.write(f"Full Features Metrics ({len(selected_features)} features):\n")
    for k, v in metrics_full.items():
        f.write(f"{k}: {v:.4f}\n")
    f.write("\nInitial Feature Importance:\n")
    for _, row in feature_importance.iterrows():
        f.write(f"{row['feature']}: {row['importance']:.6f}\n")
    f.write("\nFeature Selection Process:\n")

# ----------------------------
# 7. Quá trình giảm thuộc tính dựa trên tất cả metric
# ----------------------------
iteration = 0
threshold = 0.001  # Ngưỡng giảm tối đa cho mỗi metric

while current_features:
    iteration += 1
    least_important = feature_importance.iloc[-1]['feature']
    current_features.remove(least_important)
    
    if not current_features:
        break

    X_subset = X_balanced[current_features]
    metrics_subset = evaluate_metrics(rf, X_subset, y_balanced)

    with open('feature_selection_results.txt', 'a') as f:
        f.write(f"\nIteration {iteration}: Removed '{least_important}', Remaining features: {len(current_features)}\n")
        for k, v in metrics_subset.items():
            f.write(f"{k}: {v:.4f}\n")

    # Kiểm tra điều kiện dừng: nếu bất kỳ metric nào giảm quá threshold, dừng
    stop = False
    for metric in metrics_full.keys():
        if metrics_subset[metric] < metrics_full[metric] - threshold:
            stop = True
            break

    if stop:
        current_features.append(least_important)
        with open('feature_selection_results.txt', 'a') as f:
            f.write(f"Stopping: Removal of '{least_important}' reduces at least one metric beyond threshold ({threshold})\n")
        break
    else:
        metrics_current = metrics_subset.copy()
        selected_features = current_features.copy()
        rf.fit(X_subset, y_balanced)
        feature_importance = pd.DataFrame({
            'feature': current_features,
            'importance': rf.feature_importances_
        }).sort_values(by='importance', ascending=False)
        with open('feature_selection_results.txt', 'a') as f:
            f.write("Updated Feature Importance:\n")
            for _, row in feature_importance.iterrows():
                f.write(f"{row['feature']}: {row['importance']:.6f}\n")

# ----------------------------
# 8. Lưu kết quả cuối cùng
# ----------------------------
with open('feature_selection_results.txt', 'a') as f:
    f.write("\nFinal Selected Features:\n")
    f.write(f"Number of selected features: {len(selected_features)}\n")
    for feature in selected_features:
        f.write(f"- {feature}\n")
    f.write("\nFinal Metrics:\n")
    for k, v in metrics_current.items():
        f.write(f"{k}: {v:.4f}\n")

selected_data = data[selected_features + ['is_dos']]
selected_data.to_csv('selected_features_data.csv', index=False)

print("Feature selection completed with multiple metrics.")
print(f"Number of selected features: {len(selected_features)}")
print("Final Metrics:", metrics_current)
print("Results saved to 'feature_selection_results.txt'")
