import matplotlib
matplotlib.use("Agg")
import pandas as pd
import matplotlib.pyplot as plt
# Load data
df = pd.read_csv('data/jobs.csv')

# Skill analysis
skills = df['Skills'].str.split(',')
all_skills = []
for s in skills:
    for skill in s:
        all_skills.append(skill.strip())

skill_counts = pd.Series(all_skills).value_counts()

# Plot skill demand
skill_counts.plot(kind='bar')
plt.title('Top In-Demand Skills for Data Analysts')
plt.xlabel('Skill')
plt.ylabel('Number of Job Postings')
plt.tight_layout()
plt.savefig('visuals/skill_demand.png')
plt.show()

# Location analysis
print(df['Location'].value_counts())

# Experience analysis
print(df['Experience_Required'].value_counts())

# Job type analysis
print(df['Job_Type'].value_counts())

# Final insights
print('Most demanded skill:', skill_counts.index[0])
print('Top hiring city:', df['Location'].value_counts().index[0])
print('Most common experience level:', df['Experience_Required'].value_counts().index[0])
print('Most common job type:', df['Job_Type'].value_counts().index[0])
