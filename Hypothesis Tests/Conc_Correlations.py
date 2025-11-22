import pandas as pd
import sqlite3
from scipy.stats import chi2_contingency

def chisquared_independence_test(df, column_a_name, column_b_name):
    # Create a cross table between two columns
    cross = pd.crosstab(df[column_a_name], df[column_b_name])
    # Use scipy's chi2_contingency to get the test statistic and the p-value
    chi2_stat, p_value, dof, expected = chi2_contingency(cross)
    # Print out the test statistics and p-value
    print(f"Chi2 Statistic for {column_a_name} and {column_b_name}: {chi2_stat}, p-value: {p_value}\n")

# Connect to the SQLite database
conn = sqlite3.connect('../Data/data.db')
query = "SELECT difficult, loved, averagehours, concs FROM courses WHERE concs IN ('C', 'N')"
df = pd.read_sql_query(query, conn)
conn.close()

# Check for any necessary data cleaning or conversion
df['difficult'] = pd.to_numeric(df['difficult'], errors='coerce')
df['loved'] = pd.to_numeric(df['loved'], errors='coerce')
df['averagehours'] = pd.to_numeric(df['averagehours'], errors='coerce')
df.dropna(inplace=True)

# Perform Chi-squared tests
#Testing if there is a correlation between the rating of the course difficulty and if the student was a concentrator.
chisquared_independence_test(df, 'difficult', 'concs')
#Testing if there is a correlation between the rating of the course enjoyment and if the student was a concentrator.
chisquared_independence_test(df, 'loved', 'concs')
#Testing if there is a correlation between the rating of the average hours spent on the course and if the student was a concentrator.
chisquared_independence_test(df, 'averagehours', 'concs')
