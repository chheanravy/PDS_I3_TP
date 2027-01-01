"""Chapter 01 — Exercise 15: Linear regression."""

from sklearn.linear_model import LinearRegression
X = [[1], [2], [3], [4]]
y = [50, 60, 70, 80]
model = LinearRegression().fit(X, y)
print("Slope/intercept:", round(model.coef_[0], 4), round(model.intercept_, 4))
print("Prediction:", round(model.predict([[5]])[0], 4))
