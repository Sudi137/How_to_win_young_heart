import pandas as pd
import seaborn as sns
import numpy as np

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)

df_base = pd.read_excel('df_base.xlsx', index_col = 0, header = 0)
df_cvd = pd.read_excel('df_cvd.xlsx', index_col = 0, header = 0)
df_frs_30y = pd.read_excel('df_frs_30y.xlsx', index_col = 0, header = 0)
df_bmx = pd.read_excel('df_bmx.xlsx', index_col = 0, header = 0)
df_alq = pd.read_excel('df_alq.xlsx', index_col = 0, header = 0)
df_dbq = pd.read_excel('df_dbq.xlsx', index_col = 0, header = 0)
df_paq = pd.read_excel('df_paq.xlsx', index_col = 0, header = 0)
df_slq = pd.read_excel('df_slq.xlsx', index_col = 0, header = 0)
#df_smqr = pd.read_excel('df_smqr.xlsx', index_col = 0, header = 0)


#df_cvd = df_cvd[df_cvd ['cvd'] == 0].copy()
# better to do this filtering in R after survey object is created.
# be mindful of this
df_frs = df_frs_30y[['frs']].copy()

df = pd.concat([df_cvd, df_frs,df_base, df_bmx, 
                df_alq, df_dbq, df_paq, df_slq], axis=1)
df.drop(df[df['year'] <= 2006].index, inplace = True)


# check one-to-one relationship
df.groupby('year').survey_cycle.nunique().max()==1

# 2008 to 2020 cycles
var_1 = ['cvd', 'frs', 'survey_cycle', 'gender', 'age', 'year', 'weight_i',
       'weight_e', 'mvar_psu', 'mvar_str',

        'weight_kg','BMI','waist_cm',
       'alcohol', 'sleep_hrs', 
       'healthy_diet',
       'meals_not_home', 'num_fast_food_pizza',

       'Sedentary_activity_mins', 
       'Walk_bicycle',
       
        'Moderate_work_activity',
        'Moderate_activities', 
        
        'Vigorous_work_activity',        
        'Vigorous_activities',

]

df_1 = df [var_1].copy()

'''
============== IMPORTANT ====================
*Becasue frs is calculated using medical examination data use weight_e

*It is important to check all the variables in your analysis and use the 
weight that is appropriate for the variable of interest that was collected o
n the smallest number of respondents, otherwise you will not obtain estimates 
appropriately adjusted for survey non-response.
'''
# Combine weights across cycles
# For var_1, we use 6 cycles hence:
df_1 ['weight'] = 1/6 * df_1['weight_e']
#df_1.shape (66148, 32)
#df_1.to_excel('df_R1.xlsx')  





# Not using these
'''
       'Num_days_walk_bicycle',
       'Walk_bicycle_transport_mins',


       'Moderate_work_days_in_week', 
       'Moderate_work_mins',         

        'Moderate_activities_days_in_week',
        'Moderate_activities_mins',

        'Vigorous_work_days_in_week', 
        'Vigorous_work_mins',

        'Vigorous_activities_days_in_week',        
        'Vigorous_activities_mins'
'''




'''
# 2014 and 2016 cycles only
var_2 = ['cvd', 'frs', 'survey_cycle', 'gender', 'age', 'year', 'weight_i',
       'weight_e', 'mvar_psu', 'mvar_str',   

        'fast_food_pizza',
        'ff_saw_nutrition',
        'ff_used_nutrition',
        'ff_use_nutrition',
        
        'restaurant_w_waiter',
        'chain_restraunt',
        'rest_saw_nutrition',
        'rest_used_nutrition',
        'rest_use_nutrition']

# 2014, 2016, 202 cycles
var_3 = ['cvd', 'frs', 'survey_cycle', 'gender', 'age', 'year', 'weight_i',
       'weight_e', 'mvar_psu', 'mvar_str',   
        'e_cigarette']



df_2 = df [df['year'].eq(2014) | df['year'].eq(2016)]
df_2 = df_2[var_2].copy()

'e_cigarette' 
df_3 = df[df['year'] > 2013]
df_3 = df_3[var_3].copy()


# For var_2, we use 2 cycles hence:
df_2 ['weight'] = 1/2 * df_2['weight_e']
#df_2.shape (20146, 19)

# For var_3, we use 3 cycles hence:
df_3 ['weight'] = 1/3 * df_3['weight_e']
#df_.shape (35706, 11)





df_2.to_excel('df_R2.xlsx')  
df_3.to_excel('df_R3.xlsx')  
'''
















