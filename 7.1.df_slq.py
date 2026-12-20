import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


#df_06 = pd.read_sas('SLQ_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('SLQ_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('SLQ_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('SLQ_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('SLQ_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('SLQ_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('SLQ_20.XPT', index = 'SEQN')

# Variables of interest #
#SEQN - Respondent sequence number
#SLD010H - How much sleep do you get (hours)? 2005 - 2014
#SLD012 - Sleep hours

df_08.rename(columns = {'SLD010H' : 'sleep_hrs'},inplace=True)
df_10.rename(columns = {'SLD010H' : 'sleep_hrs'},inplace=True)
df_12.rename(columns = {'SLD010H' : 'sleep_hrs'},inplace=True)
df_14.rename(columns = {'SLD010H' : 'sleep_hrs'},inplace=True)
df_16.rename(columns = {'SLD012' : 'sleep_hrs'},inplace=True)
df_20.rename(columns = {'SLD012' : 'sleep_hrs'},inplace=True)

# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06, 
                df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

df_slq = df[['sleep_hrs']].copy()

df_slq.sleep_hrs.replace([77, 99], np.nan, inplace=True)
#df_dbq.DBD895.replace([5555, 7777, 9999], np.nan, inplace=True)

# drop all rows having nan in all columns
df_slq.dropna(axis=0, how = 'all', inplace= True)


print(df_slq.count())
df_slq.to_excel('df_slq.xlsx')  


'''
df_frs = pd.read_excel('df_final.xlsx', index_col = 0, header = 0)
df_frs = df_frs[df_frs['age'] < 40].copy()

df_frs_slq = df_frs.join(df_slq, on='SEQN')


for v in df_dbq.columns:    
    df_t = df_frs_dbq[['frs', v]].copy()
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
    
'''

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

# Export as excel


