import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


#df_02 = pd.read_sas('DBQ_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('DBQ_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('DBQ_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('DBQ_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('DBQ_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('DBQ_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('DBQ_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('DBQ_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('DBQ_20.XPT', index = 'SEQN')

# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06, 
                df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

# Variables of interest #
#SEQN - Respondent sequence number
#DBQ700 - How healthy is the diet **- people who "think" they eat healthy
    #1- excellent, 5-poor
#DBD895 - # of meals not home prepared- 
#DBD900 - # of meals from fast food or pizza place
#CBQ505 - Eat at fast food/pizza places ****
# 1- yes, 2-no
#CBQ535 - Saw nutrition info on fast food menu * **
# 1- yes, 2-no
#CBQ540 - Used nutrition info to choose fast foods ** ?
# 1- yes, 2-no
#CBQ545 - Would use fast food nutrition info
# 1- often, 4- never
#CBQ550 - Eat at restaurants w/ waiter **
# 1- yes, 2-no
#CBQ552 - Is it a chain-restaurant? ** *
# 1- yes, 2-no
#CBQ580 - Saw nutrition info on restaurant menu ** *
# 1- yes, 2-no
#CBQ585 - Used nutrition info in restaurant 
# 1- yes, 2-no
#CBQ590 - Would use restaurant nutrition info **
# 1- often, 4- never




df_dbq = df[['DBQ700', 'DBD895', 'DBD900', 'CBQ505', 'CBQ535',
             'CBQ540', 'CBQ545', 'CBQ550', 'CBQ552', 'CBQ580',
             'CBQ585', 'CBQ590']].copy()

df_dbq.DBQ700.replace([7, 9], np.nan, inplace=True)
df_dbq.DBD895.replace([5555, 7777, 9999], np.nan, inplace=True)
df_dbq.DBD900.replace([5555, 7777, 9999], np.nan, inplace=True)
df_dbq.CBQ505.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ535.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ540.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ545.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ550.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ552.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ580.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ585.replace([7, 9], np.nan, inplace=True)
df_dbq.CBQ590.replace([7, 9], np.nan, inplace=True)

df_dbq.rename(columns = {
                          'DBQ700': 'healthy_diet',
                          'DBD895': 'meals_not_home',
                          'DBD900': 'num_fast_food_pizza',                         
                          'CBQ505': 'fast_food_pizza',
                          'CBQ535': 'ff_saw_nutrition',
                          'CBQ540': 'ff_used_nutrition',  
                          'CBQ545': 'ff_use_nutrition',                           
                          'CBQ550': 'restaurant_w_waiter',    
                          'CBQ552': 'chain_restraunt',                          
                          'CBQ580': 'rest_saw_nutrition',
                          'CBQ585': 'rest_used_nutrition',
                          'CBQ590': 'rest_use_nutrition',
                          },
                                     inplace=True)

# drop all rows having nan in all columns
df_dbq.dropna(axis=0, how = 'all', inplace= True)
print(df_dbq.count())

df_dbq.to_excel('df_dbq.xlsx')  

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


