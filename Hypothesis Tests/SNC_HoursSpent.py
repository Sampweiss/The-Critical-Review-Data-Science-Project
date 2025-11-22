import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp, ttest_ind, ttest_rel, chi2_contingency
import sqlite3
import matplotlib.pyplot as plt

def one_sample_ttest(values, population_mean):
    # TODO: Use scipy's ttest_1samp
    # (https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_1samp.html)
    # to get the t-statistic and the p-value. You can use the default fields (e.g., nan_policy)

    # TODO: Print out the tstats and pvalue to determine your answer
    # to the questions
    tstats, pvalue = ttest_1samp(values, population_mean)
    print("p value: ", pvalue)
    # and then we'll return tstats and pvalue
    return tstats, pvalue


def two_sample_ttest(values_a, values_b):
    # TODO: Use scipy's ttest_ind
    # (https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html)
    # to get the t-statistic and the p-value. You can use the default fields (e.g., nan_policy)

    # TODO: You can print out the tstats, pvalue, and other necessary
    # calculations to determine your answer to the questions
    tstats, pvalue = ttest_ind(values_a, values_b)
    print("p value: ", pvalue)
    # and then we'll return tstats and pvalue
    return tstats, pvalue


def paired_ttest(values_a, values_b):
    # TODO: Use scipy's ttest_rel
    # (https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html)
    # to get the test tatistic and the p-value. You can use the default fields (e.g., nan_policy)

    # TODO: You can print out the tstats and pvalue to determine your answer
    # to the questions
    tstats, pvalue = ttest_rel(values_a, values_b)
    print("p value: ", pvalue)
    # and then we'll return tstats and pvalue
    return tstats, pvalue


def chisquared_independence_test(df, column_a_name, column_b_name):
    ## Stencil: Error check input - do not modify this part
    assert all_variable_names_in_df([column_a_name, column_b_name], df)

    # TODO: Create a cross table between the two columns a and b
    # Hint: If you are unsure how to do this, refer to the stats lab!
    cross = pd.crosstab(df[column_a_name], df[column_b_name])
    # TODO: Use scipy's chi2_contingency
    # (https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html)
    # to get the test statistic and the p-value
    tstats, pvalue, degrees, exp = chi2_contingency(cross)
    # TODO: You can print out the test statistics and pvalue to determine your answer
    # to the questions
    print("p value: ", pvalue)

    # and then we'll return tstats and pvalue
    return tstats, pvalue

import matplotlib.pyplot as plt

def labeled_bar_chart(data):
    
    bars = plt.bar(range(4), data, align='center', color=["red", "blue", "green", "purple"])
    for bar in bars:
        yval = bar.get_height()  # Get the height of the bar
        plt.text(bar.get_x() + bar.get_width()/2, yval, round(yval, 1),  # Position the text
            ha='center', va='bottom')  # Center the text horizontally and adjust vertically

    plt.xlabel('Dataset')
    plt.ylabel('Mean')
    plt.xticks(range(4), ["grade average hours", "grade max hours", "S/NC average hours", "S/NC max hours"], fontsize=8)
    plt.title('Mean Bar Chart')
    plt.savefig("bar_graph.png")

class Report():
    def __init__(self, ls):
        self.course_id = ls[0]
        self.non_concs = ls[1]
        self.difficult = ls[2]
        self.assignments_worthwhile = ls[3]
        self.class_materials = ls[4]
        self.learned = ls[5]
        self.loved = ls[6]
        self.grading_speed = ls[7]
        self.grading_fairness = ls[8]
        self.effective = ls[9]
        self.efficient = ls[10]
        self.encouraged = ls[11]
        self.passionate = ls[12]
        self.receptive = ls[13]
        self.available_feedback = ls[14]
        self.concs = ls[15]
        self.requirement = ls[16]
        self.grade = ls[17]
        self.average_hours = float(ls[18])
        self.max_hours = float(ls[19])
        self.subject = ls[20]
        self.section = ls[21]

conn = sqlite3.connect('../Data/data.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM courses')
rows = cursor.fetchall()
cursor.close()
conn.close()
data_list = [Report(row) for row in rows if len(str(row[18])) != 0 and len(str(row[19])) != 0
and str(row[18]).replace('.', '', 1).isdigit() and str(row[19]).replace('.', '', 1).isdigit()]
# print([d.average_hours for d in data_list[:5]])
# print([d.max_hours for d in data_list[:5]])

# Hypothesis: Students taking a course for a grade will spend more time than those taking it S/NC.
# a.k.a. Average hours and max hours will be greater for those who take entries with A, B, or C, than those with S

grade_average = [rep.average_hours for rep in data_list if rep.grade == "A" or rep.grade == "B" or rep.grade == "C"]
grade_max = [rep.max_hours for rep in data_list if rep.grade == "A" or rep.grade == "B" or rep.grade == "C"]
snc_average = [rep.average_hours for rep in data_list if rep.grade == "S"]
snc_max = [rep.max_hours for rep in data_list if rep.grade == "S"]

grade_average_mean = sum(grade_average) / len(grade_average)
grade_max_mean = sum(grade_max) / len(grade_max)
snc_average_mean = sum(snc_average) / len(snc_average)
snc_max_mean = sum(snc_max) / len(snc_max)

average_tstats, average_pvalue = two_sample_ttest(grade_average, snc_average)
max_tstats, max_pvalue = two_sample_ttest(snc_max, grade_max)

print(grade_average_mean)
print(snc_average_mean)
print(average_pvalue)
print(grade_max_mean)
print(snc_max_mean)
print(max_pvalue)

labeled_bar_chart([grade_average_mean, grade_max_mean, snc_average_mean, snc_max_mean])