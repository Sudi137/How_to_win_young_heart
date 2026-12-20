import pandas as pd
import seaborn as sns
import numpy as np

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)

#df_02 = pd.read_sas('BMX_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('BMX_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('BMX_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('BMX_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('BMX_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('BMX_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('BMX_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('BMX_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('BMX_20.XPT', index = 'SEQN')

# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06,
                df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

'''
# Variables of interest #
SEQN - Respondent sequence number
BMXWT - Weight (kg)
BMXHT - Standing Height (cm)
BMXBMI - Body Mass Index (kg/m**2)
BMXWAIST - Waist Circumference (cm)
'''

df_bmx = df[['BMXWT','BMXHT' , 'BMXBMI', 'BMXWAIST']].copy()

# drop all rows having nan in all columns
#df_bmx.dropna(axis=0, how = 'all', inplace= True)

df_bmx.rename(columns = {'BMXWT': 'weight_kg',
                         'BMXHT': 'height_cm',
                         'BMXBMI': 'BMI',    
                         'BMXWAIST': 'waist_cm'},inplace=True)

# Export as excel
df_bmx.to_excel('df_bmx.xlsx')  

'''
# check some descriptives
print (df_bmx['Weight'].describe())
print (df_bmx['Height'].value_counts())
print (df_bmx['BMI'].value_counts())
print (df_bmx['Waist'].value_counts())

#sns.scatterplot(data = df_bmx, x= 'Weight', y= 'Waist')
#sns.scatterplot(data = df_bmx, x= 'Waist', y= 'BMI')

#df.isna().any()
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])
#sns.scatterplot(data = df, x= 'DR1IALCO', y= 'DR1ICARB')
'''


