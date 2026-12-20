import pandas as pd
import seaborn as sns
import numpy as np


df_1 = pd.read_excel('df_R1.xlsx', index_col = 0, header = 0)

df_2 = df_1[df_1['cvd'] == 0].copy()

df = df_2[df_2['age'] <= 30]


'''
['cvd', 'frs', 'survey_cycle', 'gender', 'age', 'year', 'weight_i',
       'weight_e', 'mvar_psu', 'mvar_str', 'weight_kg', 'BMI', 'waist_cm',
       'alcohol', 'sleep_hrs', 'healthy_diet', 'meals_not_home',
       'num_fast_food_pizza', 'Sedentary_activity_mins', 'Walk_bicycle',
       'Moderate_work_activity', 'Moderate_activities',
       'Vigorous_work_activity', 'Vigorous_activities', 'weight']
'''

'''
#Regression R-squared
var = 'Sedentary_activity_mins'
#'sleep_hrs' #'waist_cm' #'BMI'

df_var = df[['frs',var, 'weight']].dropna(how = 'any', axis = 0)

import statsmodels.api as sm
x = df_var[var].values
y = df_var[['frs']].values
x = sm.add_constant(x)

# initialise a LR model
model = sm.OLS(y, x)
results = model.fit()
print(results.summary())

mod_wls = sm.WLS(y, x, weights=df_var['weight'].values)
res_wls = mod_wls.fit()
print(res_wls.summary())
'''
'''
df_1s [['frs', 'healthy_diet', 'weight']].dropna(how = 'any', axis = 0).shape
Out[25]: (5762, 3)

df_1s [['frs', 'healthy_diet', 'weight']].dropna(how = 'any', axis = 0)['weight'].sum()
Out[26]: 41,177,740

df_h_ma_poor.dropna(how = 'any', axis = 0)['weight'].sum()
    
.dropna(how = 'any', axis = 0)
'''




'''
ax = sns.boxplot(data = df_1, x= 'cvd', y='frs')
ax.set(xlabel='CVD', ylabel='Framingham Risk Score')
ax.set_xticklabels(["NO","YES"])
'''
#plt.show()
#plt.close()

'''
ax = sns.regplot(data = df_1, x= 'weight_kg', y='frs')
ax.set(xlabel='Weight (Kg)', ylabel='Framingham Risk Score')
#ax.set_xticklabels(['Excellent','Very Good','Good','Fair',
#                    'Poor'])
'''

