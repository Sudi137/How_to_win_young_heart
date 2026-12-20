import pandas as pd
import seaborn as sns
import numpy as np

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


#df_02 = pd.read_sas('MCQ_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('MCQ_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('MCQ_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('MCQ_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('MCQ_10.XPT', index = 'SEQN')

df_12 = pd.read_sas('MCQ_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('MCQ_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('MCQ_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('MCQ_20.XPT', index = 'SEQN')

# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06,
                df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

'''
MCQ160b - Ever told had congestive heart failure
MCQ160c - Ever told you had coronary heart disease
MCQ160d - Ever told you had angina/angina pectoris
MCQ160e - Ever told you had heart attack
MCQ160f - Ever told you had a stroke
'''

df_cvd = df[['MCQ160B','MCQ160C' , 'MCQ160D', 'MCQ160E','MCQ160F' ]].copy()
df_cvd.replace([7,9], np.nan, inplace=True)

#drop all rows having nan in all columns
#df_cvd.dropna(axis=0, how = 'all', inplace= True)


df_yes = df_cvd[    df_cvd['MCQ160B'].eq(1)| 
                    df_cvd['MCQ160C'].eq(1)|
                    df_cvd['MCQ160D'].eq(1)|
                    df_cvd['MCQ160E'].eq(1)|
                    df_cvd['MCQ160F'].eq(1) 
                    ] #  4372 people
print ('Total yes=', df_yes.shape[0])

# Code: 1 = any form of CVD
#       0 = no CVD
#       -1 = cannot determine, hence ignore, 

df_cvd['cvd'] = np.where (
                          df_cvd['MCQ160B'].eq(1)|
                          df_cvd['MCQ160C'].eq(1)|  
                          df_cvd['MCQ160D'].eq(1)|
                          df_cvd['MCQ160E'].eq(1)|  
                          df_cvd['MCQ160F'].eq(1)  
                          , 1,
                          np.where (df_cvd['MCQ160B'].eq(2) &
                                    df_cvd['MCQ160C'].eq(2) &
                                    df_cvd['MCQ160D'].eq(2) &
                                    df_cvd['MCQ160E'].eq(2) &
                                    df_cvd['MCQ160F'].eq(2),
                                    0, -1))
# 
df_cvd['cvd'].replace([-1], np.nan, inplace=True)

df_cvd.drop(columns = ['MCQ160B','MCQ160C' , 'MCQ160D', 'MCQ160E','MCQ160F'],
            inplace=True)
df_cvd.to_excel('df_cvd.xlsx')  


'''
#How good is FRS in detcting CVD?***
df_frs = pd.read_excel('df_final.xlsx', index_col = 0, header = 0)
df_frs.drop(columns = ['cvd'], inplace = True)

#df_frs = df_frs[df_frs['age'] < 40].copy()
df_frs_y = df_frs.join(df_cvd, on='SEQN')
df_frs_y.dropna(axis=0, how = 'any', inplace= True)

print(df_frs_y.count())
df_frs_y.groupby('year')['cvd'].count()

sns.boxplot(data = df_frs_y, x = df_frs_y['cvd'], y = df_frs_y['frs'])
df_frs_y.groupby('cvd').mean()['frs']
'''
