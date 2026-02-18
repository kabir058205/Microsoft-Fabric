#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_033_python_1
# 
# New notebook

# In[1]:


# library imports
import pandas as pd

# abfss file path to lakehouse folder
file_path = "abfss://ada1ba44-70b7-41af-b6b1-aaa27c630134@onelake.dfs.fabric.microsoft.com/d86d76ca-5ab2-490c-86f0-9326cd186063/Files/fabric_de_series_033"

# file name in folder
file_name = "movies.csv"

# read csv file using pandas to dataframe
df_movies_csv = pd.read_csv(f"{file_path}/{file_name}", sep=',')

# display pandas dataframe
display(df_movies_csv)


# In[3]:


# library imports
import pandas as pd

# default file api path to lakehouse folder
file_path = "/lakehouse/default/Files/fabric_de_series_033"

# file name in folder
file_name = "movies.csv"

# read csv file using pandas to dataframe
df_movies_csv = pd.read_csv(f"{file_path}/{file_name}", sep=',')

# display pandas dataframe
display(df_movies_csv)


# In[5]:


# library imports
import pandas as pd
import deltalake

# abfss file path to lakehouse file folder
file_path = "abfss://ada1ba44-70b7-41af-b6b1-aaa27c630134@onelake.dfs.fabric.microsoft.com/d86d76ca-5ab2-490c-86f0-9326cd186063/Files/fabric_de_series_033"

# file name in folder
file_name = "movies.csv"

# read csv file using pandas to dataframe
df_movies_csv = pd.read_csv(f"{file_path}/{file_name}", sep=',')

# abfss file path to lakehouse table folder
table_path = "abfss://ada1ba44-70b7-41af-b6b1-aaa27c630134@onelake.dfs.fabric.microsoft.com/d86d76ca-5ab2-490c-86f0-9326cd186063/Tables/fabric_de_series_033"

# delta table name
table_name = "movies"

# storage options
storage_options = {"bearer_token": notebookutils.credentials.getToken("storage"), "use_fabric_endpoint": "true"}

# write data to delta table
deltalake.write_deltalake(f"{table_path}/{table_name}", df_movies_csv, mode='overwrite', schema_mode='overwrite', storage_options=storage_options)


# In[6]:


# library imports
import pandas as pd
import deltalake

# abfss file path to lakehouse file folder
file_path = "abfss://ada1ba44-70b7-41af-b6b1-aaa27c630134@onelake.dfs.fabric.microsoft.com/d86d76ca-5ab2-490c-86f0-9326cd186063/Files/fabric_de_series_033"

# file name in folder
file_name = "movies.csv"

# read csv file using pandas to dataframe
df_movies_csv = pd.read_csv(f"{file_path}/{file_name}", sep=',')

# abfss file path to lakehouse table folder
table_path = "abfss://ada1ba44-70b7-41af-b6b1-aaa27c630134@onelake.dfs.fabric.microsoft.com/d86d76ca-5ab2-490c-86f0-9326cd186063/Tables/fabric_de_series_033"

# delta table name
table_name = "movies"

# storage options
storage_options = {"bearer_token": notebookutils.credentials.getToken("storage"), "use_fabric_endpoint": "true"}

# write data to delta table
deltalake.write_deltalake(f"{table_path}/{table_name}", df_movies_csv, mode='overwrite', schema_mode='overwrite', storage_options=storage_options)

# read delta table to pandas dataframe
df_movies_delta = deltalake.DeltaTable(f"{table_path}/{table_name}", storage_options=storage_options).to_pandas()

# display data
display(df_movies_delta)


# In[7]:


# library imports
import pandas as pd
import deltalake
import duckdb

# abfss file path to lakehouse table folder
table_path = "abfss://ada1ba44-70b7-41af-b6b1-aaa27c630134@onelake.dfs.fabric.microsoft.com/d86d76ca-5ab2-490c-86f0-9326cd186063/Tables/fabric_de_series_033"

# delta table name
table_name = "movies"

# storage options
storage_options = {"bearer_token": notebookutils.credentials.getToken("storage"), "use_fabric_endpoint": "true"}

# read delta table to pandas dataframe
df_movies_delta = deltalake.DeltaTable(f"{table_path}/{table_name}", storage_options=storage_options).to_pandas()

# query data using duckdb
df_movies_delta_query = duckdb.sql("select *, 'abc' as new_col from df_movies_delta").df()

# diplay data
display(df_movies_delta_query)


# In[9]:


# library imports
import duckdb

# use duckdb delta scan to query delta table directly
display(duckdb.sql("select *, 1 as new_col from delta_scan('/lakehouse/default/Tables/fabric_de_series_033/movies')").df())

