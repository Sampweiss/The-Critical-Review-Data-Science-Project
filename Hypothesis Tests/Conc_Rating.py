import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp, ttest_ind, ttest_rel, chi2_contingency
import sqlite3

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

class Report():
    def __init__(self, ls):
        self.course_id = ls[0]
        self.non_concs = ls[1]
        self.difficult = ls[2]
        self.assignments_worthwhile = int(ls[3])
        self.class_materials = int(ls[4])
        self.learned = int(ls[5])
        self.loved = int(ls[6])
        self.grading_speed = ls[7]
        self.grading_fairness = int(ls[8])
        self.effective = int(ls[9])
        self.efficient = ls[10]
        self.encouraged = int(ls[11])
        self.passionate = int(ls[12])
        self.receptive = int(ls[13])
        self.available_feedback = int(ls[14])
        self.concs = ls[15]
        self.requirement = ls[16]
        self.grade = ls[17]
        self.average_hours = ls[18]
        self.max_hours = ls[19]
        self.subject = ls[20]
        self.section = ls[21]

conn = sqlite3.connect('../Data/data.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM courses')
rows = cursor.fetchall()
cursor.close()
conn.close()
data_list = [Report(row) for row in rows if 
             str(row[3]) != '' and str(row[3]).lower() != "n/a" and
             str(row[4]) != '' and str(row[4]).lower() != "n/a" and 
             str(row[5]) != '' and str(row[5]).lower() != "n/a" and 
             str(row[6]) != '' and str(row[6]).lower() != "n/a" and
             str(row[8]) != '' and str(row[8]).lower() != "n/a" and 
             str(row[9]) != '' and str(row[9]).lower() != "n/a" and
             str(row[11]) != '' and str(row[11]).lower() != "n/a" and 
             str(row[12]) != '' and str(row[12]).lower() != "n/a" and 
             str(row[13]) != '' and str(row[13]).lower() != "n/a" and
             str(row[14]) != '' and str(row[14]).lower() != "n/a"
]
"""
Currently I am thinking of doing a t-test over if concentrators rate their classes 
higher than anyone else.

My first thought is to check the normality of the population which holds if the 
population is greater than approximately 30, which means it definitely holds for our 
sample size of 1,413. 

Now what I am thinking of doing if this makes statistical sense is getting a 
population mean of non-concentrators and how they have rated classes. 
Then from there, comparing this value to the values concentrators rate the class at to 
see if there is a statistical difference. 

In terms of what I used to determine if courses were ranked higher, 
I defined rank as the assignments worthwhile + class materials + learned + loved + 
grading fairness + effective + encouraged + passionate + receptive + available feedback, 
which each are scored on a scale of 1-5 with 5 being the highest, 
meaning the highest score a class can get is 50. 
"""

""" 
Null Hypothesis: Students who are concentrators DO NOT rate courses higher overall than Students who are not concentrators
Alternative Hypothesis: Students who are concentrators rate courses higher overall than Students who are not concentrators
"""

concentrators = [rep.assignments_worthwhile + rep.class_materials + 
                 rep.learned + rep.loved + rep.grading_fairness + 
                 rep.effective + rep.encouraged + rep.passionate + 
                 rep.receptive + rep.available_feedback
                 for rep in data_list if rep.concs == "C"]
non_concentrators = [rep.assignments_worthwhile + rep.class_materials + 
                 rep.learned + rep.loved + rep.grading_fairness + 
                 rep.effective + rep.encouraged + rep.passionate + 
                 rep.receptive + rep.available_feedback
                 for rep in data_list if rep.concs == "N" or rep.concs == "D"]

"""
Right here I am going to check to see if the size of the non concentrators and 
concentrators population is large enough to be considered approximately normal by the 
central limit theorem which I believe they will be, but want to make sure of.
"""
print("Non-concentrators population size: " + str(len(non_concentrators)) + "\n")
print("Concentrators population size: " + str(len(concentrators)) + "\n")

"""
The non-concentrator population does appear to be smaller than the concentrator population.
Non-concentrator: n= 556
Concentrator: n = 720
Both are approximately normal
"""

tstats, p_value = two_sample_ttest(concentrators,non_concentrators)

print(tstats)
print(p_value)

"""
Our p-value is 0.6306048653198741, which is not statistically significant, meaning that 
we do not reject the null hypothesis that Students who are concentrators DO NOT rate 
courses higher overall than Students who are not concentrators.
"""