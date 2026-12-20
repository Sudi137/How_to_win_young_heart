#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import statsmodels
from statsmodels.nonparametric.smoothers_lowess import lowess
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from scipy import stats

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
plt.rcParams["font.family"] = 'Arial'


plt.rcParams['figure.figsize'] = [6.0, 4.0]
plt.rcParams['figure.dpi'] = 120

plt.rc('font', size=10)          # controls default text sizes
plt.rc('axes', titlesize=10)     # fontsize of the axes title
plt.rc('axes', labelsize=12)    # fontsize of the x and y labels
plt.rc('xtick', labelsize=10)    # fontsize of the tick labels
plt.rc('ytick', labelsize=10)    # fontsize of the tick labels
plt.rc('legend', fontsize=12)    # legend fontsize
plt.rc('figure', titlesize=14)  # fontsize of the figure title



from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


df = pd.read_excel('df_frs_analysis.xlsx', index_col = 0, header = 0)


df = df.drop([
#not wanted    
       'Weight_day_1_on_day_1',
       'Weight_day_2_on_day_1', 'Breast_feed_day_1',
       'Number of days of intake_1', 'Weight_day_1_on_day_2',
       'Weight_day_2_on_day_2', 'Breast_feed_day_2',
       'Number of days of intake_2'], axis = 1)

#y = 'frs'
var_d = ['frs','age', 'gender', 'smk', 'dia',
       'tchol', 'hdl', 'sbp', 'sbp_treat']
'''
var = [
       'Energy (kcal)', 'Protein (gm)', 'Carbohydrate (gm)',
       'Total sugars (gm)', 'Dietary fiber (gm)', 'Total fat (gm)',
       'Total saturated fatty acids (gm)',
       'Total monounsaturated fatty acids (gm)',
       'Total polyunsaturated fatty acids (gm)', 'Cholesterol (mg)',
       'Vitamin E as alpha-tocopherol (mg)',
       'Added alpha-tocopherol (Vitamin E) (mg)', 'Retinol (mcg)',
       'Vitamin A, RAE (mcg)', 'Alpha-carotene (mcg)', 'Beta-carotene (mcg)',
       'Beta-cryptoxanthin (mcg)', 'Lycopene (mcg)',
       'Lutein + zeaxanthin (mcg)', 'Thiamin (Vitamin B1) (mg)',
       'Riboflavin (Vitamin B2) (mg)', 'Niacin (mg)', 'Vitamin B6 (mg)',
       'Total folate (mcg)', 'Folic acid (mcg)', 'Food folate (mcg)',
       'Folate, DFE (mcg)', 'Vitamin B12 (mcg)', 'Added vitamin B12 (mcg)',
       'Vitamin C (mg)', 'Vitamin K (mcg)', 'Calcium (mg)', 'Phosphorus (mg)',
       'Magnesium (mg)', 'Iron (mg)', 'Zinc (mg)', 'Copper (mg)',
       'Sodium (mg)', 'Potassium (mg)', 'Selenium (mcg)', 'Caffeine (mg)',
       'Theobromine (mg)', 'Alcohol (gm)']
'''
var = ['frs', 'Caffeine (mg)', 'Alcohol (gm)', 'Total fat (gm)',
       'Total saturated fatty acids (gm)',
       'Total monounsaturated fatty acids (gm)',
       'Total polyunsaturated fatty acids (gm)', 'Cholesterol (mg)']



df_t = df[var].copy()

for v in var:    
    if len ( df_t[v].unique()) < 5 :
        rg_plt = sns.boxplot(data = df_t, x = df_t[v], y = df_t['frs'])
    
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
df_x = df[var].copy()
df_y = df['frs'].copy()

# remove outliers
df_x = df_x[(np.abs(stats.zscore(df_x)) < 3).all(axis=1)]

df_xy = df_x.join(df_y, on='SEQN')

df = df_x.join(df_y, on='SEQN')

for v in var:    
    rg_plt = sns.regplot(data = df, x = df[v], y = df['frs'],
              marker = ".", line_kws = dict (color="r"), 
              scatter_kws = dict(alpha=0.3))
    plt.xlabel(v)
    plt.tight_layout()
    plt.show()
    #fig = rg_plt.get_figure()
    #fig.savefig ("reg_"+ v +".png")
    plt.close()
'''



'''
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor



df_x = df[var].copy()
df_y = df['frs'].copy()
df_xy = df_x.join(df_y, on='SEQN')
df = df_x.join(df_y, on='SEQN')

X = df_xy[var].values
y = df_xy['frs'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)


# Fit regression model
regr_1 = DecisionTreeRegressor(max_depth=5)
regr_2 = DecisionTreeRegressor(max_depth=10)

regr_1.fit(X_train, y_train)
regr_2.fit(X_train, y_train)

# Predict
y_1 = regr_1.predict(X_test)
y_2 = regr_2.predict(X_test)

# Plot the results
#plt.figure()
sns.regplot(x = y_test, y = y_1, marker = ".", line_kws = dict (color="r"), 
            scatter_kws = { 'alpha' : 0.3, "color": "green"})
plt.xlabel("data")
plt.ylabel("regr_1")
plt.title("Decision Tree Regression")
plt.legend()
plt.show()

sns.regplot(x = y_test, y = y_2, marker = ".", line_kws = dict (color="r"), 
            scatter_kws = { 'alpha' : 0.3, "color": "orange"})
plt.xlabel("data")
plt.ylabel("regr_2")
plt.title("Decision Tree Regression")
plt.legend()
plt.show()

'''


'''
#++++++++++++++ P C A +++++++++++++++++++++++++++++++++++
x = df_xy[var].values
y = df_xy['frs'].values

# Standardizing the features
x = StandardScaler().fit_transform(x)

pca = PCA (n_components = 5)
Principal_Components = pca.fit_transform(x)

print("pca.explained_variance_ratio_", pca.explained_variance_ratio_)

df_PC = pd.DataFrame(data = Principal_Components, index = df_xy.index,
              columns = ['PC_1', 'PC_2', 'PC_3', 'PC_4', 'PC_5',])
                          #'PC_6', 'PC_7', 'PC_8', 'PC_9', 'PC_10'])

#df_pc = pd.concat([df_PC, df_xy['frs'].to_frame()], axis = 1)
df_pc = df_PC.join(df_xy['frs'].to_frame(), on='SEQN')

PCloadings = pca.components_.T * np.sqrt(pca.explained_variance_)
components = df_x.columns.tolist()
df_loading = pd.DataFrame ( PCloadings,
                          columns=('PC_1', 'PC_2', 'PC_3', 'PC_4', 'PC_5',))
                                   #'PC_6', 'PC_7', 'PC_8', 'PC_9', 'PC_10'))
df_loading["variable"] = components
print(df_loading)

'''

'''
#df_t = df.copy()
#ag = 60
#df_t = df[df.smk == 1 ]
df_t = df[df.age < 30 ]

# remove outliers
df_x = df_t[var].copy()
df_y = df_t['frs'].copy()

df_x = df_x[(np.abs(stats.zscore(df_x)) < 3).all(axis=1)]
df_xy = df_x.join(df_y, on='SEQN')
df_t = df_x.join(df_y, on='SEQN')

for v in var:    
    if len ( df_t[v].unique()) < 5 :
        rg_plt = sns.boxplot(data = df_t, x = df_t[v], y = df_t['frs'])
    
    else:
        rg_plt = sns.regplot(data = df_t, x = df_t[v], y = df_t['frs'],
                    marker = ".", line_kws = dict (color="r"), 
                    scatter_kws = dict(alpha=0.3))
    plt.xlabel(v)
    plt.tight_layout()
    plt.show()
    #fig = rg_plt.get_figure()
    #fig.savefig ("reg_"+ v +".png")
    plt.close()
'''    




#df_60 = df[df.age > 60]


#sns.histplot(df['age'])
#sns.boxplot(data=df, x = df['gender'], y = df['frs'])
#sns.regplot(data=df, x = df['age'], y = df['frs'], 
#    marker="$\circ$", line_kws=dict(color="r"))


# Export as excel
#df.to_excel('df......xlsx')  
