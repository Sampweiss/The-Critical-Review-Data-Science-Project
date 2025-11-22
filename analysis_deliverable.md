Hypothesis test 1: Conc/Rate class higher
Test file: Hypothesis Tests/Conc_Rating.py

The first hypothesis test that we chose to study was if concentrators were more likely to rate classes higher than non-concentrators. Thus, we had the following hypothesis:

Null Hypothesis: Students who are concentrators DO NOT rate courses higher overall than Students who are not concentrators
Alternative Hypothesis: Students who are concentrators rate courses higher overall than Students who are not concentrators

We define how students rank their classes on the value of the following sum features: class materials, learned, loved, grading fairness, effective, encouraged, passionate, receptive, and available feedback, which each are scored on a scale of 1-5 with 5 being the highest, meaning the highest score a class can get is 50. 

We chose to do a one sample t-test over if concentrators rate their classes higher than anyone else. The reason that we chose this test is because we were able to get a population mean of non-concentrators and the ratings of the concentrators, and could see if there was a statistically significant difference between them. If there was, this would mean that there is likely to be a difference between students who are concentrators ranking courses higher than those who are not. We did also consider utilizing a two sample t-test, where we compared the values of each of these samples (concentrators/non-concentrators) to see if there is a significant difference. We used the p-value and t-test statistic to evaluate what the results meant. For data cleaning and restructuring, we got rid of any of the N/A values or NaN. 

Our Results are as follows:
Non-concentrators population size: 556
Concentrators population size: 720
p value:  0.6306048653198741
T-Test Statistic: 0.4810816050788191

The first thing we wanted to do was make sure that both sizes were approximately normal, which they were. From here, we found that the p-value is 0.6306048653198741, which is not statistically significant, meaning that we do not reject the null hypothesis that students who are concentrators DO NOT rate courses higher overall than students who are not concentrators. Our reaction to the results was that we were surprised. We figured that students who were concentrating in a class tend to be more passionate about the subject being taught and thus rank the course higher, but that does not appear to be the case. 

With that in mind, we do not think that the results corresponded with our initial belief in the data. We think that there are a lot of other confounding variables that could have influenced this result to be the way it ended up. While students may be concentrators and passionate about the course they are taking, they could also be more picky about the content being taught, they could be concentrating on the subject because of its job prospects, or they could just generally disagree with the teaching style of the course. In this way, we do believe that the results are accurate despite not coinciding with our initial belief. 

We do not think that the tools for analysis that we chose were appropriate. We think that we should not have used the population mean of the non-concentrators separately and rather should have used the two sample t-test between the two collections of values. We think that this would have been more accurate for comparing the two values rather than pushing the non-concentrators into their own population and calculating that mean, especially considering there were a lot more concentrators than non-concentrators. 

We think that the data was adequate for our analysis, however, we do think having a larger amount could have been more helpful so that there were more entries in the non-concentrators and concentrators comparison. We could have remedied this by adding data from past critical review years. 

Hypothesis test 2: SNC/hours spent
Test file: Hypothesis Tests/SNC_HoursSpent.py

Our hypothesis was that people taking courses for a grade are more likely to spend greater average and max hours than those taking courses for SNC. Note that this is not controlled for the specific course because we do not have enough data points for any individual course. Therefore, this is taking into account the differences regarding which courses people will take for SNC or a grade as a factor that will affect our results.

We chose to use a two-sample T-test because we have two samples to compare the means of: those taking classes SNC and those taking classes for a grade. We decided to measure success of the tests by using a p-value cutoff of 0.05 as per typical convention.

The main difficulty we had with this was that the max hours and average hours fields were inputted as strings, meaning the answers may not even be numeric (e.g. “7-8” or “nine” or “a lot”). Therefore, I decided to ignore any data points that were not strictly numeric. While this may mean losing some important information, the vast majority of the data will still remain.

Results:
Grade mean average hours: 5.359594594594594
SNC mean average hours: 5.086705202312139
Two-sample t-test p-value: 0.41616838630686437
Grade mean max hours: 10.575495495495495
SNC mean max hours: 10.034682080924856
Two-sample t-test p-value: 0.35761972839867884

According to these results, we must fail to reject the null hypotheses for both average hours and max hours. Although the mean grade hours are bigger than the SNC hours in both cases, with p-values of 0.416 and 0.358, they are not statistically significant. This does slightly surprise me, as I was expecting that people taking a class for a grade would put more hours into it because the stakes are higher. I am reasonably confident in the results, but it is still important to consider that we are not controlling for specific classes.

These results do not correspond with my initial belief of the data for the previously stated reasons. The only explanation I can come up with for this is that I was simply wrong, and people taking a class SNC will spend the same amount of time. I believe the tools I used (two-sample t-test) were correct for this hypothesis because I had two separate samples to compare. Finally, the data we had may not have been as adequate as it could have been because we didn’t have enough to control for class. We could have remedied this by having significantly more data so we could perform tests on individual classes.

Hypothesis test 3: Chi-Squared Test: Correlations with Concentrators
Test file: Conc_Correlations.py

We decided to investigate whether certain course attributes significantly correlated with whether a student is a concentrator or not (concs = ‘C’ or ‘N’). We specifically chose three variables: ‘difficult’ which represents how difficult the course was rated, ‘loved’ which represents how much enjoyment the course gave the student, and ‘averagehours’ which represents the average amount of hours per week spent on the course. 

Null Hypothesis (H0): There is no association between the course attributes ('difficult', 'loved', 'averagehours') and a student's status as a concentrator.
Alternative Hypothesis (H1): There is an association between at least one of the course attributes and a student's status as a concentrator.

We chose the Chi-squared test for independence to investigate the relationship between each course attribute ('difficult', 'loved', 'averagehours') and the student's concentrator status. The Chi-squared test was chosen for its applicability in assessing the independence between two categorical variables.

For each attribute:
-A cross-tabulation was created between the course attribute and the 'concs' status. This tabulation counts the frequency of each rating category for concentrators and non-concentrators, respectively.
-We then applied the chi2_contingency method from SciPy's stats module, which computes the Chi-squared statistic and p-value from the contingency table. These outputs help determine whether there is a statistically significant association between the attribute and the concentrator status.


Data Preparation:
Data cleaning involved converting 'difficult', 'loved', and 'averagehours' to numeric types, handling non-numeric entries, and removing any rows with 'N/A' or missing values. We also filtered out data where 'concs' was 'D', assuming it does not indicate a clear concentrator status (maybe).

Results:

Chi-Squared Statistic for 'difficult' and 'concs': 80.882, p-value: 1.13e-16
Chi-Squared Statistic for 'loved' and 'concs': 2.754, p-value: 0.5998
Chi-Squared Statistic for 'averagehours' and 'concs': 124.758, p-value: 2.72e-12

Interpretation and Evaluation:
The results showed a significant association between 'difficult' and 'averagehours' with the concentrator status, but not for 'loved'. These outcomes suggest that how challenging a course is and the time commitment it demands may influence a student's decision to concentrate, while their affection for the course does not significantly sway this decision.

Given the p-values for 'difficult' and 'averagehours', we reject the null hypothesis for these variables, indicating significant associations with concentrator status. However, we fail to reject the null hypothesis for 'loved', suggesting no significant association.

Reflection:
These findings underscore the complexity of factors influencing a student's decision to concentrate. While the statistical significance found in 'difficult' and 'averagehours' suggests clear trends, the absence of such in 'loved' challenges our initial assumptions about emotional engagement's role in academic decisions. This discrepancy invites further investigation into how students balance academic rigor and personal enjoyment in their educational pursuits. Future studies could benefit from a broader dataset and perhaps a mixed-methods approach to delve deeper into these dynamics.




Machine learning model 1: Multiple Linear Regression with Ridge Regularization

The goal with this multiple linear regression is to create a predictor to see if a student will learn from a course based on multiple explanatory variables. 

Explanatory Variables: difficult, assignments-worthwhile, class-materials, loved, 
effective, efficient, encouraged, passionate, receptive, available-feedback
Dependent Variable: learned

We used the multiple linear regression algorithm because we figured it would be an accurate way to account for multiple variables and use them to predict a value. We considered other forms of regression, but the multiple linear regression felt as though it would deal the best with weighting the most features and utilizing ridge regularization. 

We actually were not originally considering using a ridge regularization, but after constructing a correlation heatmap found that no two features were extremely heavily correlated. Because of this, we were not comfortable removing any of the features we had selected. Thus, we decided to use the ridge regularization as a way of penalizing those factors with higher coefficients. 

The metrics we used to measure success were the mean squared error and mean absolute error. We decided that using both of these metrics would give us a better view of the error in the model. The mean squared error would tell us the distance squared error between the regression and the mean absolute error, the absolute value of the mean error. With these two values, we could see how our predicted results could vary from the actual value. 

One of the challenges that we did face when evaluating the model was determining the correct alpha value of the ridge regularization. Whenever we trained our model on different data it would select different alpha values, and so we had to shift which alpha values were in the array quite often to see which ones it would start to average out to. From here, we just felt unsure of our alpha selection and if it was accurate. For cleaning and restructuring the data, we got rid of the N/A and NaN values in the dataset for the features we were using.

The results are shown below:
The best value of alpha is: {'alpha': 25}
The best score for the best Ridge estimator is: -0.3233460244377878
mean_squared_error train :  0.3250249012538023
mean_absolute_error train :  0.3983214906774173
mean_squared_error test :  0.2370796746987927
mean_absolute_error test :  0.35359719115891886

Note the results above show the exact challenge we ran into in selecting the alpha value, as we ended up choosing an alpha value of 20, but it was varying quite a bit. 

Our interpretation of the results is that the error appears to be relatively low for our model. Considering that the score it's predicting is out of 5, this gives an approximately 4-8% threshold of error on our test data set. We were excited to see a pretty good score on the test dataset as we were worried about overfitting given the sheer amount of features that we were considering, but it appears the regularization did its job rather effectively. With that, we are quite satisfied with our prediction accuracy. We think that we got the accuracy and success measure that we did because each of the features we selected were not too heavily correlated and for those that were we penalized coefficient values using the regularization. We think that separating into development, training, and testing datasets also helped, though having more data could have been beneficial for our project and accuracy. That being said, we are confident in our results and were happily surprised to see the prediction model’s accuracy. We are decently confident without results, however, the variable alpha value definitely has us a little worried and fearful of an error we could have made in the process. 

We find that the results correspond with our initial belief that the features we selected will be good predictors of how much a student could learn from a class. We think that by accounting for multiple factors and tuning this value with a hyperparameter, we are able to create a relatively accurate model that tells us the success of classes in terms of teaching students. We also think that the method we used was appropriate as it accounted for the multiple factors, allowed for ridge regularization, and did so in a seemingly accurate manner. I do think we could have considered other regression models like logistic regression and maybe compared results, but are plenty happy with how this one turned out. Additionally, we do recognize that we could have used other regularization techniques, but it appears that ridge regularization worked pretty well. 
We think that the data was adequate for our analysis, however, we do think having a larger amount could have been more helpful so that there were more entries for the training, testing, and validation data split. We think that having more data could have allowed for us to get a more accurate reading of the alpha value. We do also think that running different regressions and seeing their results on a bigger dataset could be interesting. We could have remedied this lack of data by adding data points from past critical review years. 

Machine learning model 2: Logistic Regression Classifier
Test File: LogisticalRegressionTest.py

Objective:
This logistic regression aims to predict whether a student is a concentrator based on three course attributes: 'difficult,' 'loved,' and 'average hours.'

Explanatory Variables:
Difficult: How challenging the course is rated.
Loved: The level of enjoyment derived from the course.
Averagehours: The average number of hours per week spent on the course.

Dependent Variable:
Concentrator Status (Concs): Whether a student is a concentrator ('C') or not ('N').

Model Choice:
We opted for logistic regression for the binary classification task, particularly when the relationship between the course attributes and the binary outcome should be roughly linear.

Validation Technique:
To ensure the model’s robustness and generalizability, we employed GridSearchCV for hyperparameter tuning, focusing on optimizing the regularization strength ('C'). This technique aided in picking the best model parameters but also validated the model performance through 10-fold cross-validation, enhancing the model's reliability across different data subsets.



Results (One Instance):

Best 'C' value: 0.1
Best accuracy score from cross-validation: ~65%
Precision: The model's precision was approximately ~65.7%, indicating that, on average, 65.7% of the model’s optimistic class predictions were correct.
Recall: The model's recall was similarly about ~ 66.3%, which measures its ability to correctly identify all actual positives.
F1 Score: The F1 score, a balance between precision and recall, was calculated as ~ 65.7%, suggesting a harmonious balance between precision and recall in our model.
AUC: ~0.645
Confusion Matrix:
[[114, 34] # True Positives: 114, False Negatives: 34
 [50, 51]] # False Positives: 50, True Negatives: 51

Model Training and Evaluation:
After finding the best parameters, we trained our logistic regression model on the training data and tested it on the test set. We used accuracy, precision, recall, and F1 score to evaluate model performance comprehensively.

Interpretation and Confidence:
The model performed with decent accuracy, and the metrics indicate a balanced performance across precision and recall. These results suggest that our model effectively differentiates between concentrators and non-concentrators. The use of regularization helped in managing overfitting, particularly given the limited number of predictors.

Model's AUC (Area Under Curve) Value: The model demonstrates a decent ability to differentiate between concentrators and non-concentrators, as indicated by an AUC significantly above 0.5, reflecting a satisfactory level of discrimination. The balanced performance across precision and recall highlights the model's effectiveness in identifying both classes without bias toward either.

Challenges and Insights:
The main challenge was the variability in the 'C' parameter, suggesting sensitivity to training data subsets. The process highlighted the necessity of careful data preparation and the importance of standardization when applying regularization.

Standardization: Standardizing the features is crucial in logistic regression, especially when using regularization. It ensures that each feature contributes equally to the decision process and improves the algorithm's convergence stability.

Conclusion:
These results demonstrate that our logistic regression model can effectively distinguish between students who are likely to be concentrators and those who are not, based on the attributes assessed ('difficult', 'loved', and 'averagehours'). The model shows solid performance in identifying concentrators. The process of cross-validation and regularization reassured us about the model's robustness and ability to generalize.

While performance is promising, ongoing refinement and incorporation of additional predictive features could further enhance model accuracy and reliability. Future efforts could explore more complex models or extended datasets to deepen the understanding of factors influencing students’ decisions to concentrate.

Overall, the chosen ML techniques and statistical tests were appropriate.
