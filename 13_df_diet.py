import pandas as pd
import seaborn as sns
import numpy as np

from warnings import simplefilter
simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


'''
# Variables of interest #
SEQN - Respondent sequence number
DR1TKCAL - Energy (kcal)
DR1TPROT - Protein (gm)
DR1TCARB - Carbohydrate (gm)
DR1TSUGR - Total sugars (gm)
DR1TFIBE - Dietary fiber (gm)
DR1TTFAT - Total fat (gm)
DR1TSFAT - Total saturated fatty acids (gm)
DR1TMFAT - Total monounsaturated fatty acids (gm)
DR1TPFAT - Total polyunsaturated fatty acids (gm)
DR1TCHOL - Cholesterol (mg)
DR1TATOC - Vitamin E as alpha-tocopherol (mg)
DR1TATOA - Added alpha-tocopherol (Vitamin E) (mg)
DR1TRET - Retinol (mcg)
DR1TVARA - Vitamin A, RAE (mcg)
DR1TACAR - Alpha-carotene (mcg)
DR1TBCAR - Beta-carotene (mcg)
DR1TCRYP - Beta-cryptoxanthin (mcg)
DR1TLYCO - Lycopene (mcg)
DR1TLZ - Lutein + zeaxanthin (mcg)
DR1TVB1 - Thiamin (Vitamin B1) (mg)
DR1TVB2 - Riboflavin (Vitamin B2) (mg)
DR1TNIAC - Niacin (mg)
DR1TVB6 - Vitamin B6 (mg)
DR1TFOLA - Total folate (mcg)
DR1TFA - Folic acid (mcg)
DR1TFF - Food folate (mcg)
DR1TFDFE - Folate, DFE (mcg)
# DR1TCHL - Total choline (mg) ######
DR1TVB12 - Vitamin B12 (mcg)
DR1TB12A - Added vitamin B12 (mcg)
DR1TVC - Vitamin C (mg)
DR1TVK - Vitamin K (mcg)
DR1TCALC - Calcium (mg)
DR1TPHOS - Phosphorus (mg)
DR1TMAGN - Magnesium (mg)
DR1TIRON - Iron (mg)
DR1TZINC - Zinc (mg)
DR1TCOPP - Copper (mg)
DR1TSODI - Sodium (mg)
DR1TPOTA - Potassium (mg)
DR1TSELE - Selenium (mcg)
DR1TCAFF - Caffeine (mg)
DR1TTHEO - Theobromine (mg)
DR1TALCO - Alcohol (gm)

DR1TS040 - SFA 4:0 (Butanoic) (gm)
DR1TS060 - SFA 6:0 (Hexanoic) (gm)
DR1TS080 - SFA 8:0 (Octanoic) (gm)
DR1TS100 - SFA 10:0 (Decanoic) (gm)
DR1TS120 - SFA 12:0 (Dodecanoic) (gm)
DR1TS140 - SFA 14:0 (Tetradecanoic) (gm)
DR1TS160 - SFA 16:0 (Hexadecanoic) (gm)
DR1TS180 - SFA 18:0 (Octadecanoic) (gm)
DR1TM161 - MFA 16:1 (Hexadecenoic) (gm)
DR1TM181 - MFA 18:1 (Octadecenoic) (gm)
DR1TM201 - MFA 20:1 (Eicosenoic) (gm)
DR1TM221 - MFA 22:1 (Docosenoic) (gm)
DR1TP182 - PFA 18:2 (Octadecadienoic) (gm)
DR1TP183 - PFA 18:3 (Octadecatrienoic) (gm)
DR1TP184 - PFA 18:4 (Octadecatetraenoic) (gm)
DR1TP204 - PFA 20:4 (Eicosatetraenoic) (gm)
DR1TP205 - PFA 20:5 (Eicosapentaenoic) (gm)
DR1TP225 - PFA 22:5 (Docosapentaenoic) (gm)
DR1TP226 - PFA 22:6 (Docosahexaenoic) (gm)

'''

var = [
'TKCAL',
'TPROT',
'TCARB',
'TSUGR',
'TFIBE',
'TTFAT',
'TSFAT',
'TMFAT',
'TPFAT',
'TCHOL',
'TATOC',
'TATOA',
'TRET',
'TVARA',
'TACAR',
'TBCAR',
'TCRYP',
'TLYCO',
'TLZ',
'TVB1',
'TVB2',
'TNIAC',
'TVB6',
'TFOLA',
'TFA',
'TFF',
'TFDFE',
#'TCHL',# not in 2002-2004 data
'TVB12',
'TB12A',
'TVC',
'TVK',
'TCALC',
'TPHOS',
'TMAGN',
'TIRON',
'TZINC',
'TCOPP',
'TSODI',
'TPOTA',
'TSELE',
'TCAFF',
'TTHEO',
'TALCO',
]

#'TS040', 'TS060', 'TS080', 'TS100', 'TS120', 'TS140', 'TS160', 'TS180',
#'TM161', 'TM181', 'TM201', 'TM221', 'TP182', 'TP183', 'TP184', 'TP204',
#'TP205', 'TP225', 'TP226']

'''
SEQN - Respondent sequence number
WTDRD1 - Dietary day one sample weight
WTDR2D - Dietary two-day sample weight
DRABF - Breast-fed infant (either day)
DRDINT - Number of days of intake
'''

'''
#-----------------------------------------------------------------------
# Deal with 2001-2002 data later on

df_02_1 = pd.read_sas('DRXTOT_02.XPT', index = 'SEQN')
v0 = ['DRX'+ v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_02 = df_02_1 [v0]


"['DRXTATOA', 'DRXTB12A', 'DRXTSODI', 'WTDR2D', 'DRABF', 'DRDINT'] not in index"

#-----------------------------------------------------------------------
'''
#--------- 2003-2004
df_04_1 = pd.read_sas('DR1TOT_04.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_04_1 = df_04_1 [v1]

df_04_2 = pd.read_sas('DR2TOT_04.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_04_2 = df_04_2 [v2]

df_04_f = df_04_1.join(df_04_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:       
        df_04_f['DRX' + v] = np.where(df_04_f['DRDINT_1'] == 2, (df_04_f['DR1' + v] + df_04_f['DR2' + v])/2,
                                                                 (df_04_f['DR1' + v]*df_04_f['DR1' + v].notna() + 
                                                                 df_04_f['DR2' + v]*df_04_f['DR2' + v].notna()))
v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']
df_04 = df_04_f [v3].copy()
df_04.dropna(axis=0, how = 'all', inplace= True) # df_04.shape =(9034, 51)


#------------------
#Some descriptive stuff
#df_04.dropna(axis=0, how = 'any', inplace= False)  # df_04.shape =(8213, 51)

#print (df_04['DRXTCARB'].describe())
#print (df_04['DRXTKCAL'].value_counts())
#print (df_04['DRXTCARB'].value_counts())
#print (df_04['DRXTSUGR'].value_counts())

#sns.boxplot(df_04[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])



#--------- 2005-2006
df_06_1 = pd.read_sas('DR1TOT_06.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_06_1 = df_06_1 [v1]

df_06_2 = pd.read_sas('DR2TOT_06.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_06_2 = df_06_2 [v2]

df_06_f = df_06_1.join(df_06_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_06_f['DRX' + v] = np.where(df_06_f['DRDINT_1'] == 2, (df_06_f['DR1' + v] + df_06_f['DR2' + v])/2,
                                                            (df_06_f['DR1' + v]*df_06_f['DR1' + v].notna() + 
                                                             df_06_f['DR2' + v]*df_06_f['DR2' + v].notna()))

v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']
df_06 = df_06_f [v3].copy()
df_06.dropna(axis=0, how = 'all', inplace= True) # df_06.shape = (9349, 51)
#------------------
#Some descriptive stuff
#df_06.dropna(axis=0, how = 'any', inplace= False)  # df_06.shape = (8257, 51)

#print (df_06['DRXTCARB'].describe())
#print (df_06['DRXTKCAL'].value_counts())
#print (df_06['DRXTCARB'].value_counts())
#print (df_06['DRXTSUGR'].value_counts())

#sns.boxplot(df_06[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])


#--------- 2007-2008
df_08_1 = pd.read_sas('DR1TOT_08.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_08_1 = df_08_1 [v1]

df_08_2 = pd.read_sas('DR2TOT_08.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_08_2 = df_08_2 [v2]

df_08_f = df_08_1.join(df_08_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_08_f['DRX' + v] = np.where(df_08_f['DRDINT_1'] == 2, (df_08_f['DR1' + v] + df_08_f['DR2' + v])/2,
                                                            (df_08_f['DR1' + v]*df_08_f['DR1' + v].notna() + 
                                                             df_08_f['DR2' + v]*df_08_f['DR2' + v].notna()))
    
v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']
df_08 = df_08_f [v3].copy()
df_08.dropna(axis=0, how = 'all', inplace= True) # df_08.shape = (9255, 51)
#------------------
#Some descriptive stuff
#df_08.dropna(axis=0, how = 'any', inplace= False)  # df_08.shape =(7711, 51)

#print (df_08['DRXTCARB'].describe())
#print (df_08['DRXTKCAL'].value_counts())
#print (df_08['DRXTCARB'].value_counts())
#print (df_08['DRXTSUGR'].value_counts())

#sns.boxplot(df_08[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])

#--------- 2009-2010
df_10_1 = pd.read_sas('DR1TOT_10.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_10_1 = df_10_1 [v1]

df_10_2 = pd.read_sas('DR2TOT_10.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_10_2 = df_10_2 [v2]

df_10_f = df_10_1.join(df_10_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_10_f['DRX' + v] = np.where(df_10_f['DRDINT_1'] == 2, (df_10_f['DR1' + v] + df_10_f['DR2' + v])/2,
                                                            (df_10_f['DR1' + v]*df_10_f['DR1' + v].notna() + 
                                                             df_10_f['DR2' + v]*df_10_f['DR2' + v].notna()))
    
v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']

df_10 = df_10_f [v3].copy()
df_10.dropna(axis=0, how = 'all', inplace= True) # df_10.shape =(9754, 51)
#------------------
#Some descriptive stuff
#df_10.dropna(axis=0, how = 'any', inplace= False)  # df_10.shape =(8279, 51)

#print (df_10['DRXTCARB'].describe())
#print (df_10['DRXTKCAL'].value_counts())
#print (df_10['DRXTCARB'].value_counts())
#print (df_10['DRXTSUGR'].value_counts())

#sns.boxplot(df_10[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])

#--------- 2011-2012
df_12_1 = pd.read_sas('DR1TOT_12.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_12_1 = df_12_1 [v1]

df_12_2 = pd.read_sas('DR2TOT_12.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_12_2 = df_12_2 [v2]

df_12_f = df_12_1.join(df_12_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_12_f['DRX' + v] = np.where(df_12_f['DRDINT_1'] == 2, (df_12_f['DR1' + v] + df_12_f['DR2' + v])/2,
                                                            (df_12_f['DR1' + v]*df_12_f['DR1' + v].notna() + 
                                                             df_12_f['DR2' + v]*df_12_f['DR2' + v].notna()))
    
v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']

df_12 = df_12_f [v3].copy()
df_12.dropna(axis=0, how = 'all', inplace= True)    #df_12.shape = (8519, 51)
#------------------
#Some descriptive stuff
#df_12.dropna(axis=0, how = 'any', inplace= False)  # df_12.shape =(7486, 51)

#print (df_12['DRXTCARB'].describe())
#print (df_12['DRXTKCAL'].value_counts())
#print (df_12['DRXTCARB'].value_counts())
#print (df_12['DRXTSUGR'].value_counts())

#sns.boxplot(df_12[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])

#--------- 2013-2014
df_14_1 = pd.read_sas('DR1TOT_14.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_14_1 = df_14_1 [v1]

df_14_2 = pd.read_sas('DR2TOT_14.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_14_2 = df_14_2 [v2]

df_14_f = df_14_1.join(df_14_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_14_f['DRX' + v] = np.where(df_14_f['DRDINT_1'] == 2, (df_14_f['DR1' + v] + df_14_f['DR2' + v])/2,
                                                            (df_14_f['DR1' + v]*df_14_f['DR1' + v].notna() + 
                                                             df_14_f['DR2' + v]*df_14_f['DR2' + v].notna()))
    
v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']

df_14 = df_14_f [v3].copy()
df_14.dropna(axis=0, how = 'all', inplace= True)    #df_14.shape = (9813, 51)
#------------------
#Some descriptive stuff
#df_14.dropna(axis=0, how = 'any', inplace= False)  # df_14.shape =(7449, 51)

#print (df_14['DRXTCARB'].describe())
#print (df_14['DRXTKCAL'].value_counts())
#print (df_14['DRXTCARB'].value_counts())
#print (df_14['DRXTSUGR'].value_counts())

#sns.boxplot(df_14[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])

#--------- 2015-2016
df_16_1 = pd.read_sas('DR1TOT_16.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_16_1 = df_16_1 [v1]

df_16_2 = pd.read_sas('DR2TOT_16.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1', 'WTDR2D', 'DRABF', 'DRDINT']
df_16_2 = df_16_2 [v2]

df_16_f = df_16_1.join(df_16_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_16_f['DRX' + v] = np.where(df_16_f['DRDINT_1'] == 2, (df_16_f['DR1' + v] + df_16_f['DR2' + v])/2,
                                                            (df_16_f['DR1' + v]*df_16_f['DR1' + v].notna() + 
                                                             df_16_f['DR2' + v]*df_16_f['DR2' + v].notna()))
    
v3 = ['DRX' + v for v in var] + ['WTDRD1_1', 'WTDR2D_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1_2', 'WTDR2D_2', 'DRABF_2', 'DRDINT_2']

df_16 = df_16_f [v3].copy()
df_16.dropna(axis=0, how = 'all', inplace= True)    #df_16.shape = (9544, 51)
#------------------
#Some descriptive stuff
#df_16.dropna(axis=0, how = 'any', inplace= False)  # df_16.shape =(6863, 51)

#print (df_16['DRXTCARB'].describe())
#print (df_16['DRDINT_2'].value_counts())
#print (df_16['DRXTCARB'].value_counts())
#print (df_16['DRXTSUGR'].value_counts())

#sns.boxplot(df_14[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])

#--------- 2017-2020
df_20_1 = pd.read_sas('DR1TOT_20.XPT', index = 'SEQN')
v1 = ['DR1'+v for v in var] + ['WTDRD1PP', 'WTDR2DPP', 'DRABF', 'DRDINT']
df_20_1 = df_20_1 [v1]

df_20_2 = pd.read_sas('DR2TOT_20.XPT', index = 'SEQN')
v2 = ['DR2'+v for v in var] + ['WTDRD1PP', 'WTDR2DPP', 'DRABF', 'DRDINT']
df_20_2 = df_20_2 [v2]

df_20_f = df_20_1.join(df_20_2, on='SEQN', lsuffix='_1', rsuffix='_2')

for v in var:
    df_20_f['DRX' + v] = np.where(df_20_f['DRDINT_1'] == 2, (df_20_f['DR1' + v] + df_20_f['DR2' + v])/2,
                                                            (df_20_f['DR1' + v]*df_20_f['DR1' + v].notna() + 
                                                             df_20_f['DR2' + v]*df_20_f['DR2' + v].notna()))
    
v3 = ['DRX' + v for v in var] + ['WTDRD1PP_1', 'WTDR2DPP_1', 'DRABF_1', 'DRDINT_1',
                                 'WTDRD1PP_2', 'WTDR2DPP_2', 'DRABF_2', 'DRDINT_2']

df_20 = df_20_f [v3].copy()

df_20.rename(columns={'WTDRD1PP_1' : 'WTDRD1_1',
                      'WTDR2DPP_1' : 'WTDR2D_1',
                      'WTDRD1PP_2' : 'WTDRD1_2', 
                      'WTDR2DPP_2' : 'WTDR2D_2'}, inplace = True)

#df_20.drop(['WTDRD1PP_1', 'WTDR2DPP_1', 'WTDRD1PP_2', 'WTDR2DPP_2'], axis=1, inplace= True)

#df_20.shape = (14300, 51)
#------------------
#Some descriptive stuff
#df_20.dropna(axis=0, how = 'any', inplace= False)  # df_20.shape =(10610, 51)

#print (df_20['DRXTCARB'].describe())
#print (df_20['DRDINT_2'].value_counts())
#print (df_20['DRXTCARB'].value_counts())
#print (df_20['DRXTSUGR'].value_counts())

#sns.boxplot(df_20[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])
#sns.scatterplot(data = df_20, x= df_20['DRXTCARB'], y = df_20 ['DRXTKCAL'])


# 'SEQN' is the index
df = pd.concat([df_04, df_06, df_08,df_10,
    df_12, df_14, df_16, df_20], ignore_index= False)

# drop all rows having nan in all columns
#df.dropna(axis=0, how = 'all', inplace= True)
#print("Any NAs?\n", df.isna().any())
#print("Count of NAs\n", df.isna().sum())

df.dropna(axis=0, how = 'any', inplace= True)
#print("Any NAs?\n", df.isna().any())
#print("Count of NAs\n", df.isna().sum())

# check some descriptives
#print (df['DRXTCARB'].describe())
#print (df['DRDINT_2'].value_counts())

#sns.boxplot(df[['DRXTCARB', 'DRXTKCAL', 'DRXTSUGR']])
#sns.scatterplot(data = df, x= df['DRXTCARB'], y = df['DRXTKCAL'])



#df_y = pd.read_excel('df_y.xlsx', index_col = 0, header = 0)
# merge df_y with df to study diet on y
#df_DRTOT_y = pd.concat([df_y, df], axis=1, join="inner", ignore_index= False)

df.to_excel('df_diet.xlsx')  

#df_DRTOT_y_mean = df_DRTOT_y.groupby('cvd').mean()
#df_DRTOT_y_mean.to_excel('df_DR1TOT_y.xlsx')  

#factors = ['DRX' + v for v in var]
#for f in factors:



'''

#print ('Total Men =', df_DR1TOT_y['RIAGENDR'].value_counts()[1.0])
#print ('Total Women =', df_DR1TOT_y['RIAGENDR'].value_counts()[2.0])

# Plot of Age vs cvd
#sns.boxplot(data=df_DR1TOT_y, x="cvd", y="BMXBMI")
#sns.boxplot(df[['DR1IALCO', 'DR1ISUGR', 'DR1ICARB']])

# Export as excel
#df_DR1TOT_y.to_excel('df_DR1TOT_y.xlsx')  
'''
