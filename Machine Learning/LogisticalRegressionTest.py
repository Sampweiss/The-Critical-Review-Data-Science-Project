import pandas as pd
import sqlite3
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report, roc_curve, roc_auc_score
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GridSearchCV

# Connect to the database
dbfile = '../Data/data.db'
con = sqlite3.connect(dbfile)

# Load data from the courses table
query = "SELECT difficult, loved, averagehours, concs FROM courses"
df = pd.read_sql_query(query, con)
con.close()

# Convert columns to numeric, coerce errors to NaN (handles non-numeric entries)
df['difficult'] = pd.to_numeric(df['difficult'], errors='coerce')
df['loved'] = pd.to_numeric(df['loved'], errors='coerce')
df['averagehours'] = pd.to_numeric(df['averagehours'], errors='coerce')

# Drop rows that are empty or N/A
df.replace('N/A', np.nan, inplace=True)
df.dropna(inplace=True)


# Filter out the rows where 'concs' is 'D'
df = df[df['concs'] != 'D']

# Define the feature matrix (X) and target vector (y)
X = df[['difficult', 'loved', 'averagehours']]
y = df['concs']

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split the data into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2)

# Using GridSearchCV to find the best regularization strength for Logistic Regression
param_grid = {'C': [0.01, 0.1, 1, 10, 100]}
log_reg = GridSearchCV(LogisticRegression(), param_grid, cv=10, scoring='accuracy')
log_reg.fit(X_train, y_train)

# Output the best parameter and score
print('The best value of C is:', log_reg.best_params_)
print('The best accuracy score for Logistic Regression is:', log_reg.best_score_)

# Train the logistic regression model with the best parameter
best_log_model = LogisticRegression(C=log_reg.best_params_['C'])
best_log_model.fit(X_train, y_train)

# Predict on the test set
predictions = best_log_model.predict(X_test)

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))


# Additional evaluation metrics
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
print("\nAccuracy:", accuracy_score(y_test, predictions))
print("Precision:", precision_score(y_test, predictions, average='weighted'))
print("Recall:", recall_score(y_test, predictions, average='weighted'))
print("F1 Score:", f1_score(y_test, predictions, average='weighted'))


# Confusion Matrix
cnf_matrix = confusion_matrix(y_test, predictions)
class_names = y.unique()

# Classification Report
print("\n",classification_report(y_test, predictions, target_names=class_names))

# # Heatmap Visualization
fig, ax = plt.subplots()
sns.heatmap(pd.DataFrame(cnf_matrix), annot=True, cmap="YlGnBu", fmt='g', xticklabels=class_names, yticklabels=class_names)
plt.title('Confusion matrix')
plt.ylabel('Actual label')
plt.xlabel('Predicted label')
plt.show()

# ROC Curve 
if len(class_names) == 2:
    y_pred_proba = best_log_model.predict_proba(X_test)[:, 1]
    fpr, tpr, _ = roc_curve(y_test, y_pred_proba, pos_label=class_names[1])
    auc = roc_auc_score(y_test, y_pred_proba)
    plt.figure()
    plt.plot(fpr, tpr, label='Logistic Regression (auc = %0.2f)' % auc)
    plt.plot([0, 1], [0, 1], 'r--')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic')
    plt.legend(loc="lower right")
    plt.show()
    print("AUC:", auc)