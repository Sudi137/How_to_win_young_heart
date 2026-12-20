import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


#df_02 = pd.read_sas('PAQ_02.XPT', index = 'SEQN')
#df_04 = pd.read_sas('PAQ_04.XPT', index = 'SEQN')
#df_06 = pd.read_sas('PAQ_06.XPT', index = 'SEQN')
df_08 = pd.read_sas('PAQ_08.XPT', index = 'SEQN')
df_10 = pd.read_sas('PAQ_10.XPT', index = 'SEQN')
df_12 = pd.read_sas('PAQ_12.XPT', index = 'SEQN')
df_14 = pd.read_sas('PAQ_14.XPT', index = 'SEQN')
df_16 = pd.read_sas('PAQ_16.XPT', index = 'SEQN')
df_20 = pd.read_sas('PAQ_20.XPT', index = 'SEQN')

# 'SEQN' is the index
df = pd.concat([#df_02, df_04, df_06,
                df_08,df_10,df_12, df_14, df_16,
                df_20], ignore_index= False)



# Variables of interest #
#SEQN - Respondent sequence number
##PAD590 - Hours watch TV or videos past 30 days
##PAD600 - Hours use computer past 30 days

#PAD615 - Minutes vigorous-intensity work **
#PAD630 - Minutes moderate-intensity work **
#PAD645 - Minutes walk/bicycle for transportation
#PAD660 - Minutes vigorous recreational activities **
#PAD675 - Minutes moderate recreational activities
#PAD680 - Minutes sedentary activity

##PAQ560 - Times per week play or exercise hard
#PAQ605 - Vigorous work activity (1 = yes, 2= no) **
#PAQ610 - Number of days vigorous work (in a week) **
#PAQ620 - Moderate work activity (1=yes, 2=no) **
#PAQ625 - Number of days moderate work
#PAQ635 - Walk or bicycle (1=yes, 2=no) **
#PAQ640 - Number of days walk or bicycle *
#PAQ650 - Vigorous recreational activities **
#PAQ655 - Days vigorous recreational activities
#PAQ665 - Moderate recreational activities (1 = yes, 2= no) **
#PAQ670 - Days moderate recreational activities


df_paq = df[['PAD615','PAD630','PAD645','PAD660', 
             'PAD675','PAD680',       
             'PAQ605','PAQ610', 'PAQ620', 'PAQ625', 'PAQ635',
             'PAQ640','PAQ650','PAQ655', 'PAQ665', 'PAQ670' ]].copy()

#df_paq.PAD590.replace([77, 99], np.nan, inplace=True)
#df_paq.PAD600.replace([77, 99], np.nan, inplace=True)
df_paq.PAD615.replace([7777, 9999], np.nan, inplace=True)
df_paq.PAD630.replace([7777, 9999], np.nan, inplace=True)
df_paq.PAD645.replace([7777, 9999], np.nan, inplace=True)
df_paq.PAD660.replace([7777, 9999], np.nan, inplace=True)
df_paq.PAD675.replace([7777, 9999], np.nan, inplace=True)
df_paq.PAD680.replace([7777, 9999], np.nan, inplace=True)

#df_paq.PAQ560.replace([777, 999], np.nan, inplace=True)
df_paq.PAQ605.replace([7, 9], np.nan, inplace=True)
df_paq.PAQ610.replace([77, 99], np.nan, inplace=True)
df_paq.PAQ620.replace([7, 9], np.nan, inplace=True)
df_paq.PAQ625.replace([77, 99], np.nan, inplace=True)
df_paq.PAQ635.replace([7, 9], np.nan, inplace=True)
df_paq.PAQ640.replace([77, 99], np.nan, inplace=True)
df_paq.PAQ650.replace([7, 9], np.nan, inplace=True)
df_paq.PAQ655.replace([77, 99], np.nan, inplace=True)
df_paq.PAQ665.replace([7, 9], np.nan, inplace=True)
df_paq.PAQ670.replace([77, 99], np.nan, inplace=True)




df_paq.rename(columns = {
                        'PAD615' : 'Vigorous_work_mins',
                        'PAD630' : 'Moderate_work_mins',
                        'PAD645' : 'Walk_bicycle_transport_mins',
                        'PAD660' : 'Vigorous_activities_mins',
                        'PAD675' : 'Moderate_activities_mins',
                        'PAD680' : 'Sedentary_activity_mins',
                        'PAQ605' : 'Vigorous_work_activity',
                        'PAQ610' : 'Vigorous_work_days_in_week',
                        'PAQ620' : 'Moderate_work_activity',
                        'PAQ625' : 'Moderate_work_days_in_week',
                        'PAQ635' : 'Walk_bicycle',
                        'PAQ640' : 'Num_days_walk_bicycle',
                        'PAQ650' : 'Vigorous_activities',
                        'PAQ655' : 'Vigorous_activities_days_in_week',
                        'PAQ665' : 'Moderate_activities',
                        'PAQ670' : 'Moderate_activities_days_in_week'
                        },inplace=True)




# drop all rows having nan in all columns
df_paq.dropna(axis=0, how = 'all', inplace= True)

#print(df_paq.count())
df_paq.to_excel('df_paq.xlsx')  



'''
df_frs = pd.read_excel('df_frs.xlsx', index_col = 0, header = 0)
#df_frs = df_frs[df_frs['age'] < 30].copy()

df_frs_paq = df_frs.join(df_paq, on='SEQN')

#print(df_frs_paq.count())

for v in df_paq.columns:    
    df_t = df_frs_paq[['frs', v]].copy()
    df_t.dropna(axis=0, how = 'any', inplace= True)
    if len (df_t[v].unique()) < 5 :
        rg_plt = sns.boxplot(data = df_t, x = df_t[v], y = df_t['frs'])

        print ("----------", v, "-----------")
        print(df_t.groupby([v]).mean()['frs'])
#        print (df_t[v].value_counts())
        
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
#print (df_paq['paq130'].value_counts())
#print (df_paq['paq155'].value_counts())

#print (df_paq['paq120Q'].sum())
#df.isna().any()
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])
#sns.scatterplot(data = df, x= 'DR1IALCO', y= 'DR1ICARB')

#df_frs = pd.read_excel('df_frs_analysis.xlsx', index_col = 0, header = 0)
# merge df_y with df_bmx to study bmxgraphics
#df_frs_paq = pd.concat([df_frs, df_paq], axis=1, join="inner", ignore_index= False)

# Plot of Age vs cvd
#sns.regplot(data = df_frs_paq, x="paq155", y="frs")# very very important
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])

# Export as excel
#df_paq.to_excel('df_paq.xlsx')  

