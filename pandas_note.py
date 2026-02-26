import pandas as pd
data = {"Name":['A','B','C'],'Age':[1,2,3]}
df=pd.DataFrame(data)
print(df)
# result
# 0    A    1
# 1    B    2
# 2    C    3
df.info() #show datatype count memusage
# result
#<class 'pandas.core.frame.DataFrame'>
#RangeIndex: 3 entries, 0 to 2
#Data columns (total 2 columns):
# #   Column  Non-Null Count  Dtype 
#---  ------  --------------  ----- 
# 0   Name    3 non-null      object
# 1   Age     3 non-null      int64 
# dtypes: int64(1), object(1)
# memory usage: 180.0+ bytes

print(df.describe()) #count min med etc
df.head(n=2) #first n
df.tail(n=2) #last n
print(df.shape) #dimension
df['Name'] #selecting columns
df[['Name','Age']] #double bracket else python think it is tuple
df.loc[1,'Name'] #df.loc[row_ind,col_name]
df.iloc[1,1] #df.iloc[row_ind,col_ind]
df[df['Name']=='A'] #filtering
df.sort_values('Age')
df.sort_index()
#df.sort_index(axis=0, level=None, ascending=True, inplace=False) axis=0 row axis=1 col
print("mean=",df.mean(numeric_only=True))