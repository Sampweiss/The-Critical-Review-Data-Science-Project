#NOTE CREDIT FOR IMPLEMENTATION IDEAS OF MULTIPLE LINEAR REGRESSION GOES TO: https://www.geeksforgeeks.org/multiple-linear-regression-with-scikit-learn/
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 
from sklearn.model_selection import train_test_split 
from sklearn.linear_model import LinearRegression 
from sklearn.metrics import mean_squared_error, mean_absolute_error 
from sklearn import preprocessing 
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV
"""
The goal with this multiple linear regression is to create a predictor to see if
a student will learn from a course based on multiple explanatory variables. 
Explanatory Variables: difficult, assignments-worthwhile, class-materials, loved, 
effective, efficient, encouraged, passionate, receptive, available-feedback
Dependent Variable: learned
"""

df = pd.read_csv('../Data/webscrape.csv')

# Drop the data we don't need, then drop the N/A data from there
df = df.drop(columns=['course-id', 'non-concs', 'concs', 'requirement', 'grade', 'averagehours', 'maxhours', 'subject', 'section'])
df = df.dropna() 

# Creating our explanatory and dependent variables
X = df.drop(columns="learned")
y = df["learned"]

# Here I am visualizing a correlation matrix which could be helpful for regularization or
# just removing values that are heavily correlated
corr = X.corr()
sns.heatmap(corr, xticklabels=corr.columns, yticklabels=corr.columns, cmap='YlGnBu', annot=True)
plt.title("Correlation Matrix for Multiple Linear Regression Features")
plt.show()

"""
What is so interesting about this heatmap is that the highest correlation value is 
0.77. While this correlation is quite high, most of the others are lower. I could 
remove one of the values, but instead, I am going to use regularization to penalize
high coeffecient values for certain features. Additionally, I decided to do a 80-10-10
training, development, and testing split.
"""
#Splitting into train and testing data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Baseline Regression based off of just the difficult variable
baseline = LinearRegression()
baseline.fit(X_train['difficult'].values.reshape(-1, 1), y_train)
baseline_pred = baseline.predict(X_test['difficult'].values.reshape(-1, 1))

print('mean_squared_error Baseline : ', mean_squared_error(y_test, baseline_pred)) 
print('mean_absolute_error Baseline : ', mean_absolute_error(y_test, baseline_pred))

# nonridge multiple linear regression 
nonridge_regression = LinearRegression()
nonridge_regression.fit(X_train, y_train)
nonridge_regression_pred = nonridge_regression.predict(X_test)

print('mean_squared_error Non-Ridge : ', mean_squared_error(y_test, nonridge_regression_pred)) 
print('mean_absolute_error Non-Ridge : ', mean_absolute_error(y_test, nonridge_regression_pred))

X_test, X_val, y_test, y_val = train_test_split(X_test, y_test, test_size=0.5) 

#Tune on the validation paramters to see what the best alpha value is:
'''
NOTE: As I kept running the model, I noticed that the alpha value would shift 
between 20 and 50 a lot, so I decided to get some more of those values in there and
so these alpha values are not what I originally had, but have been adjusted. That being said,
I did end up seeing 20 a lot again, so I went with that alpha value.
'''
alpha_values = {'alpha':[0.01, 0.05, 1, 2, 3, 5, 8, 10, 20, 25, 30, 35, 40, 45, 50, 100]}
ridge= GridSearchCV(Ridge(), alpha_values, scoring='neg_mean_squared_error', cv=10 )
print('The best value of alpha is:',ridge.fit(X_val,y_val).best_params_)
print('The best score for the best Ridge estimator is:',ridge.fit(X,y).best_score_)

#Train the ridge multiple regressions model, fit it, and predict on test
best_ridge_model= Ridge(alpha=20)
best_ridge_model.fit(X_train,y_train)
predictions_train = best_ridge_model.predict(X_train)
predictions = best_ridge_model.predict(X_test)

#Print the mode evaluations
print( 
  'mean_squared_error train : ', mean_squared_error(y_train, predictions_train)) 
print( 
  'mean_absolute_error train : ', mean_absolute_error(y_train, predictions_train)) 

print( 
  'mean_squared_error test : ', mean_squared_error(y_test, predictions)) 
print( 
  'mean_absolute_error test : ', mean_absolute_error(y_test, predictions)) 

#Do the same thing, but with dropped term effective and recpetive
X.drop(columns=["effective", "receptive"])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
X_test, X_val, y_test, y_val = train_test_split(X_test, y_test, test_size=0.5) 

alpha_values = {'alpha':[0.01, 0.05, 1, 2, 3, 5, 8, 10, 20, 25, 30, 35, 40, 45, 50, 100]}
ridge= GridSearchCV(Ridge(), alpha_values, scoring='neg_mean_squared_error', cv=10 )
print('The best value of alpha is:',ridge.fit(X_val,y_val).best_params_)
print('The best score for the best Ridge estimator is:',ridge.fit(X,y).best_score_)

#Train the ridge multiple regressions model, fit it, and predict on test
best_ridge_model= Ridge(alpha=20)
best_ridge_model.fit(X_train,y_train)
predictions_train = best_ridge_model.predict(X_train)
predictions = best_ridge_model.predict(X_test)

#Print the mode evaluations
print( 
  'mean_squared_error train - Drop Effective and Receptive: ', mean_squared_error(y_train, predictions_train)) 
print( 
  'mean_absolute_error train - Drop Effective and Receptive:: ', mean_absolute_error(y_train, predictions_train)) 

print( 
  'mean_squared_error test - Drop Effective and Receptive:: ', mean_squared_error(y_test, predictions)) 
print( 
  'mean_absolute_error test - Drop Effective and Receptive:: ', mean_absolute_error(y_test, predictions)) 