import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
# data = pd.DataFrame({
#     'hours': [2, 4, 6, 8, 9],
#     'pass':  [0, 0, 1, 1, 1]
# })
#
# X = data[['hours']]
# y = data['pass']
#
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y,
#     test_size=0.2,
#     random_state=42
# )
#
# print(X_train.shape)
# print(X_test.shape)
#
#
# import pandas as pd
#
# data = pd.DataFrame({
#     'hours': [2, 4, 6, 8, 10]
# })
#
# scaler = StandardScaler()
#
# scaled = scaler.fit_transform(data)
#
# print(scaled)
#
# data = pd.DataFrame({
#     'city': ['Chennai', 'Bangalore', 'Mumbai', 'Chennai']
# })
#
# encoder = OneHotEncoder()
#
# encoded = encoder.fit_transform(data[['city']])
#
# print(encoded.toarray())

# df = pd.DataFrame({
#     "Age": [25, 30, 35],
#     "Salary": [50000, 70000, 90000],
#     "City": ["Bangalore", "Chennai", "Delhi"]
# })

# print(df)
# Note:Means:
#
# "num" → transformer name
#
# StandardScaler() → transformation
#
# ["Age", "Salary"] → columns to apply

# Correct ML flow:
# 1. Split first
# X_train, X_test, y_train, y_test = train_test_split(X, y)

# 2. Fit only on training data
# preprocessor.fit(X_train)

# 3. Transform both
# X_train_processed = preprocessor.transform(X_train)
# X_test_processed = preprocessor.transform(X_test)

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["Age", "Salary"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["City"])
    ]
)

# Full pipeline
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

# Pipeline with Accuracy
# from sklearn.metrics import accuracy_score
#
# # Train
# model.fit(X_train, y_train)
#
# # Predict
# y_pred = model.predict(X_test)
#
# # Evaluate
# accuracy = accuracy_score(y_test, y_pred)
#
# print(accuracy)



# Pipeline + GridSearchCV (Very Important)

# Pipelines become powerful with hyperparameter tuning.

# from sklearn.model_selection import GridSearchCV
#
# params = {
#     "classifier__C": [0.1, 1, 10]
# }
#
# grid = GridSearchCV(model, params, cv=5)
# grid.fit(X_train, y_train)
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# Data
df = pd.DataFrame({
    "Age": [25, 30, 35, 40],
    "Salary": [50000, 70000, 90000, 110000],
    "City": ["Bangalore", "Chennai", "Delhi", "Chennai"],
    "Target": [0, 1, 1, 0]
})

X = df[["Age", "Salary", "City"]]
y = df["Target"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Preprocessing
preprocessor = ColumnTransformer([
    ("num", StandardScaler(), ["Age", "Salary"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["City"])
])

# Pipeline
pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", LogisticRegression())
])

# Train
pipeline.fit(X_train, y_train)

# Predict
pred = pipeline.predict(X_test)

print(pred)