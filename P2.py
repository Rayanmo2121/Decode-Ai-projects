import pandas as pd

from sklearn.datasets import load_iris

iris_data = load_iris()

X = pd.DataFrame(iris_data.data, columns=iris_data.feature_names) 

y = iris_data.target 

print("Features (X):")
print(X.head())
print("\nTarget Classes (y):")
print(y[:5])

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, shuffle=True)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)

print("حجم بيانات التدريب (80%):", X_train_scaled.shape)
print("حجم بيانات الاختبار (20%):", X_test_scaled.shape)

from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=5)

model.fit(X_train_scaled, y_train)

predictions = model.predict(X_test_scaled)

print("التنبؤات التي استنتجها النموذج:")
print(predictions)
print("\nالنتائج الحقيقية للمقارنة:")
print(y_test)


from sklearn.metrics import confusion_matrix, classification_report

print("--- مصفوفة الارتباك (Confusion Matrix) ---")
print(confusion_matrix(y_test, predictions))

print("\n--- تقرير التقييم الشامل (Classification Report) ---")
print(classification_report(y_test, predictions, target_names=iris_data.target_names))

