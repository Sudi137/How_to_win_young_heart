import pandas as pd
import seaborn as sns
import numpy as np

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


#df_02 = pd.read_sas('DEMO_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('DEMO_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('DEMO_06.XPT', index = 'SEQN')

df_08 = pd.read_sas('DEMO_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('DEMO_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('DEMO_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('DEMO_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('DEMO_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('DEMO_20.XPT', index = 'SEQN')

#df_02 ['year'] = 2002 
#df_04 ['year'] = 2004
#df_06 ['year'] = 2006
df_08 ['year'] = 2008
df_10 ['year'] = 2010
df_12 ['year'] = 2012
df_14 ['year'] = 2014
df_16 ['year'] = 2016
df_20 ['year'] = 2020


#WTINTPRP - Full sample interview weight
#WTMECPRP - Full sample MEC exam weight
#SDMVPSU - Masked variance pseudo-PSU
#SDMVSTRA - Masked variance pseudo-stratum

df_20.rename(columns = { 'WTINTPRP': 'WTINT2YR',                         
                          'WTMECPRP': 'WTMEC2YR'},
                                     inplace=True)


# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06,
                df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

'''
# Variables of interest #
SEQN - Respondent sequence number
RIAGENDR - Gender # 1- Male, 2- Female
RIDAGEYR - Age at Screening Adjudicated - Recode
RIDAGEMN - Age in Months at Screening - Recode - lots of missing values
RIDAGEEX - Age in Months at Exam - Recode - lots of missing values

WTINT2YR - Full Sample 2 Year Interview Weight
WTMEC2YR - Full Sample 2 Year MEC Exam Weight
SDMVPSU - Masked Variance Pseudo-PSU
SDMVSTRA - Masked Variance Pseudo-Stratum

'''

df_base = df[['SDDSRVYR', 'RIAGENDR','RIDAGEYR', 'year', 'WTINT2YR', 'WTMEC2YR',
              'SDMVPSU', 'SDMVSTRA']].copy()
# drop all rows having nan in all columns
#df_demo.dropna(axis=0, how = 'all', inplace= True)

df_base.rename(columns = {'SDDSRVYR': 'survey_cycle',
                          'RIAGENDR': 'gender',
                          'RIDAGEYR': 'age',
                          'WTINT2YR': 'weight_i',                          
                          'WTMEC2YR': 'weight_e',
                          'SDMVPSU': 'mvar_psu',
                          'SDMVSTRA': 'mvar_str'},
                                     inplace=True)

df_base.to_excel('df_base.xlsx')  

# check some descriptives
#df_demo.shape = (57593, 3)
#print (df_demo['Gender'].value_counts())
#print (df_demo['Age'].value_counts())
#print (df_demo['year'].value_counts())

#print ('Total Men =', df_demo['Gender'].value_counts()[1.0])
#print ('Total Women =', df_demo['Age'].value_counts()[2.0])
#df.isna().any()

#sns.boxplot(data = df_demo, x = df_demo['Gender'], y= df_demo['Age'])           
#sns.scatterplot(data = df, x= 'DR1IALCO', y= 'DR1ICARB')
#sns.histplot(df_demo['Age'])