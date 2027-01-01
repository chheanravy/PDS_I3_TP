"""1.3.6 — Example 22: Classification."""

from sklearn.tree import DecisionTreeClassifier
X = [[20], [35], [45], [60], [80], [95]]
y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict([[70]]))
