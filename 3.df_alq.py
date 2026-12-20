import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)

#df_02 = pd.read_sas('ALQ_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('ALQ_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('ALQ_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('ALQ_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('ALQ_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('ALQ_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('ALQ_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('ALQ_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('ALQ_20.XPT', index = 'SEQN')


#ALQ121 - Past 12 mo how often drink alcoholic bev
#ALQ120Q - How often drink alcohol over past 12 mos

#ALQ150 - Ever have 5 or more drinks every day?
#ALQ151 - Ever have 4/5 or more drinks every day?


df_20.rename(columns = {'ALQ151':'ALQ150'},inplace=True)
df_20.replace([7,9], np.nan, inplace=True)
df_16.rename(columns = {'ALQ151':'ALQ150'},inplace=True)
df_16.replace([7,9], np.nan, inplace=True)
df_14.rename(columns = {'ALQ151':'ALQ150'},inplace=True)
df_14.replace([7,9], np.nan, inplace=True)
df_12.rename(columns = {'ALQ151':'ALQ150'},inplace=True)
df_12.replace([7,9], np.nan, inplace=True)



# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06, 
                df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

# Variables of interest #
#SEQN - Respondent sequence number
#ALQ120Q /121 - How often drink alcohol over past 12 mos
#ALQ130 - Avg # alcoholic drinks/day - past 12 mos

#ALQ150 - Ever have 5 or more drinks every day? **
#            (1 = yes, 2= no) (40770, 1)



#For ALQ150
df_alq = df[['ALQ150']].copy()
df_alq.replace([7,9], np.nan, inplace=True)
#df_alq.dropna(axis=0, how = 'all', inplace= True)

df_alq.rename(columns = {'ALQ150': 'alcohol'}, inplace = True)
# Export as excel
df_alq.to_excel('df_alq.xlsx')  


'''
df_frs = pd.read_excel('df_frs.xlsx', index_col = 0, header = 0)
#df_frs = df_frs[df_frs['age'] < 30].copy()
df_frs_alq = df_frs.join(df_alq, on='SEQN', how = 'inner')
df_frs_alq = df_frs_alq[['frs', 'alcohol']].copy()
sns.boxplot(data = df_frs_alq, x = df_frs_alq['alcohol'], y = df_frs_alq['frs'])
plt.show()
plt.close()

#df_frs_alq_kde = df_frs_alq.pivot(columns='ALQ150', values= 'frs') 

#sns.kdeplot(data=df_frs_alq_kde) 
#plt.show()
#plt.close()

print (df_frs_alq.groupby('ALQ150').mean())
'''

'''
#For ALQ130
df_alq = df[['ALQ120Q']].copy()
df_alq.replace([666, 777, 999], np.nan, inplace=True)
df_alq.dropna(axis=0, how = 'all', inplace= True)
print(df_alq.isna().sum())
df_frs = pd.read_excel('df_frs.xlsx', index_col = 0, header = 0)
#df_frs = df_frs[df_frs['age'] < 30].copy()
df_frs_alq = df_frs.join(df_alq, on='SEQN', how = 'inner')
sns.regplot(data = df_frs_alq, x = df_frs_alq['ALQ120Q'], 
               y = df_frs_alq['frs'])

'''
# check some descriptives

# Plot of Age vs cvd
#sns.regplot(data = df_frs_alq, x="ALQ155", y="frs")# very very important
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])


