import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)

#df_02 = pd.read_sas('DBQ_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('DBQ_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('DBQ_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('DUQ_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('DUQ_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('DUQ_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('DUQ_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('DUQ_16.XPT', index = 'SEQN')
#df_20 = pd.read_sas('DUQ_20.XPT', index = 'SEQN')

# 'SEQN' is the index
df = pd.concat([df_08,df_10,df_12, df_14, df_16],
               ignore_index= False)

# Variables of interest #
#SEQN - Respondent sequence number
#DUQ230 - # days used marijuana or hashish/month
#DUQ272 - # of time you used cocaine in life
#DUQ280 - # of days used cocaine/month
#DUQ320 - # of days used heroin/month
#DUQ352 - # times used methamphetamine in life
#DUQ360 - # days used methamphetamine/month

df_duq = df[['DUQ230', 'DUQ272', 'DUQ280', 'DUQ320', 'DUQ352',
             'DUQ360']].copy()

df_duq.DUQ230.replace([99, 777, 999], np.nan, inplace=True)
df_duq.DUQ272.replace([77, 99], np.nan, inplace=True)
df_duq.DUQ280.replace([777, 999], np.nan, inplace=True)
df_duq.DUQ320.replace([77, 99], np.nan, inplace=True)
df_duq.DUQ352.replace([77, 99], np.nan, inplace=True)
df_duq.DUQ360.replace([77, 99], np.nan, inplace=True)

df_duq.rename(columns = {
                          'DUQ230': 'marijuana_pm',
                          'DUQ272': 'cocaine_life',
                          'DUQ280': 'cocaine_pm',
                          'DUQ320': 'heroin_pm',
                          'DUQ352': 'methamphetamine_life',
                          'DUQ360': 'methamphetamine_pm'
                          }, inplace=True)

# drop all rows having nan in all columns
df_duq.dropna(axis=0, how = 'all', inplace= True)
print(df_duq.count())

df_duq.to_excel('df_duq.xlsx')  

'''
df_frs = pd.read_excel('df_final.xlsx', index_col = 0, header = 0)
df_frs = df_frs[df_frs['age'] < 40].copy()

df_frs_duq = df_frs.join(df_duq, on='SEQN')


for v in df_duq.columns:    
    df_t = df_frs_duq[['frs', v]].copy()
    df_t.dropna(axis=0, how = 'any', inplace= True)
    if len (df_t[v].unique()) < 8 :
        rg_plt = sns.boxplot(data = df_t, x = df_t[v], y = df_t['frs'])
        print ("---------------------")
        print(df_t.groupby([v]).mean()['frs'])
        print (df_t[v].value_counts())
        plt.show()
        plt.close()
        
        df_t_kde = df_t.pivot(columns = v, values= 'frs') 
        sns.kdeplot(data=df_t_kde) 
        plt.show()
        plt.close()
    
    else:
        rg_plt = sns.regplot(data = df_t, x = df_t[v], y = df_t['frs'],#lowess=True,
                    marker = ".", line_kws = dict (color="r"), 
                    scatter_kws = dict(alpha=0.3))
        plt.xlabel(v)
        plt.tight_layout()
        plt.show()
        #fig = rg_plt.get_figure()
        #fig.savefig ("reg_"+ v +".png")
        plt.close()

# check some descriptives
#print (df_dbq['dbq130'].value_counts())
#print (df_dbq['dbq155'].value_counts())

#print (df_dbq['dbq120Q'].sum())
#df.isna().any()
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])
#sns.scatterplot(data = df, x= 'DR1IALCO', y= 'DR1ICARB')

#df_frs = pd.read_excel('df_frs_analysis.xlsx', index_col = 0, header = 0)
# merge df_y with df_bmx to study bmxgraphics
#df_frs_dbq = pd.concat([df_frs, df_dbq], axis=1, join="inner", ignore_index= False)

# Plot of Age vs cvd
#sns.regplot(data = df_frs_dbq, x="dbq155", y="frs")# very very important
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])


'''
