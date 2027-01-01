"""Chapter 01 — Exercise 14: Classification."""

from sklearn.tree import DecisionTreeClassifier
X = [[20], [40], [60], [90]]
y = ["Fail", "Fail", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict([[75]])[0])
