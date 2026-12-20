import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


#df_02 = pd.read_sas('DBQ_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('DBQ_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('DBQ_06.XPT', index = 'SEQN')
#df_08 = pd.read_sas('SMQRTU_08.XPT', index = 'SEQN')
#df_10 = pd.read_sas('SMQRTU_10.XPT', index = 'SEQN')
#df_12 = pd.read_sas('SMQRTU_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('SMQRTU_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('SMQRTU_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('SMQRTU_20.XPT', index = 'SEQN')

# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06, df_08,df_10,df_12, 
    df_14, df_16, df_20], ignore_index= False)

# Variables of interest #
#SEQN - Respondent sequence number
#SMQ849 - # days smoked e-cigarette last 5 days

df_smqr = df[['SMQ849']].copy()
df_smqr.SMQ849.replace([7, 9], 1, inplace=True)

df_smqr.rename(columns = {'SMQ849': 'e_cigarette',},inplace=True)

# drop all rows having nan in all columns
df_smqr.dropna(axis=0, how = 'all', inplace= True)
print(df_smqr.count())

df_smqr.to_excel('df_smqr.xlsx')  


'''
df_frs = pd.read_excel('df_final.xlsx', index_col = 0, header = 0)
#df_frs = df_frs[df_frs['age'] < 50].copy()

df_frs_smqr = df_frs.join(df_smqr, on='SEQN')
'''

'''
df_frs = pd.read_excel('df_frs.xlsx', index_col = 0, header = 0)
df_frs = df_frs[df_frs['Age'] < 80].copy()

df_frs_dbq = df_frs.join(df_dbq, on='SEQN')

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


