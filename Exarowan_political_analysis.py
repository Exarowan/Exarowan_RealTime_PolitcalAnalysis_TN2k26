import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel(r'C:\Users\Admin\OneDrive\Desktop\election_2k26.xlsx')


#  DATA CLEANING
df['Age_Category'] = df['Age_Category'].str.strip()
df['Area_Type'] = df['Area_Type'].str.strip()
df['Gender'] = df['Gender'].str.strip()


#  KPI DASHBOARD
total_voters = len(df)

gender_dist = df['Gender'].value_counts(normalize=True) * 100
area_dist = df['Area_Type'].value_counts(normalize=True) * 100
party_dist = df['Party_Supported'].value_counts(normalize=True) * 100

top_party = df['Party_Supported'].value_counts().idxmax()
top_party_vote = df['Party_Supported'].value_counts().max()

print("\n ===== KPI DASHBOARD =====")
print("Total Voters:", total_voters)
print("\nGender %:\n", gender_dist)
print("\nArea %:\n", area_dist)
print("\nTop Party:", top_party)
print("Top Party Votes:", top_party_vote)

#  CHART 1: Vote Share (%)
plt.figure()
party_dist.head(6).plot(kind='bar')
plt.title("Vote Share (%) - Top Parties")
plt.xlabel("Party")
plt.ylabel("Percentage")
plt.show()

#  CHART 2: Gender Distribution (%)
plt.figure(der Distribution (%)")
plt.xlabel("Gender")
plt.ylabel("Perce)
gender_dist.plot(kind='bar')
plt.title("Genntage")
plt.show()


#  CHART 3: Urban vs Rural (%)
plt.figure()
area_dist.plot(kind='bar')
plt.title("Urban vs Rural (%)")
plt.xlabel("Area Type")
plt.ylabel("Percentage")
plt.show()


#  CHART 4: Age Group Analysis
plt.figure()
df['Age_Category'].value_counts(normalize=True).plot(kind='bar')
plt.title("Age Group Distribution (%)")
plt.xlabel("Age Category")
plt.ylabel("Percentage")
plt.xticks(rotation=45)
plt.show()

#  CHART 5: Party vs Area (STACKED)
cross_area = pd.crosstab(df['Area_Type'], df['Party_Supported'], normalize='index') * 100

plt.figure()
cross_area.plot(kind='bar', stacked=True)
plt.title("Party Preference by Area (%)")
plt.xlabel("Area Type")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.show()

#  CHART 6: Party vs Gender
cross_gender = pd.crosstab(df['Gender'], df['Party_Supported'], normalize='index') * 100

plt.figure()
cross_gender.plot(kind='bar', stacked=True)
plt.title("Party Preference by Gender (%)")
plt.xlabel("Gender")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.show()


#  TOP 10 CONSTITUENCY ANALYSIS
top_const = df['Assembly_Constituency_Name'].value_counts().head(10)

plt.figure()
top_const.plot(kind='bar')
plt.title("Top 10 Constituencies by Voters")
plt.xlabel("Constituency")
plt.ylabel("Voter Count")
plt.xticks(rotation=45)
plt.show()

#  SAVE KPI OUTPUT (IMPORTANT FOR PROJECT)
kpi_df = pd.DataFrame({
    "Metric": ["Total Voters", "Top Party", "Top Party Votes"],
    "Value": [total_voters, top_party, top_party_vote]
})

kpi_df.to_excel("kpi_summary.xlsx", index=False)

print("\n KPI file saved as kpi_summary.xlsx")