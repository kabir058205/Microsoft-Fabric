#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_037_read_write_wh
# 
# New notebook

# # Read from and write data to Microsoft Fabric Warehouse
# ## Prerequisites
# - Runtime 1.3 (or above)

# ## Imports for the connector

# In[1]:


import com.microsoft.spark.fabric
from com.microsoft.spark.fabric.Constants import Constants


# ## Writing data 

# In[3]:


from pyspark.sql.types import StructType, StructField, IntegerType, StringType

# Sample data
data = [(1, "Alice", 25), (2, "Bob", 30), (3, "Charlie", 35)]

# Define schema
schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("name", StringType(), True),
    StructField("age", IntegerType(), True)
])

# Create DataFrame
df_input = spark.createDataFrame(data, schema=schema)


# ### Four modes
# 1. **ErrorIfExists (default save mode)**: If destination table exists, then the write is aborted with an exception returned to the callee. Else, a new table is created with data.
# 2. **Ignore**: If the destination table exists, then the write will ignore the write request without returning an error. Else, a new table is created with data.
# 3. **Overwrite**: If the destination table exists, then existing data in the destination is replaced with data. Else, a new table is created with data.
# 4. **Append**: If the destination table exists, then the new data is appended to it. Else, a new table is created with data.

# ### Writing data within the same workspace
# **Syntax:**
# ```
# df.write.mode(<mode>).synapsesql("<warehouse name>.<schema name>.<table name>")
# ```

# In[ ]:


df_input.write.mode("errorifexists").synapsesql("wh_fabric_de_series.fabric_de_series_037.person")


# In[7]:


df_input.write.mode("ignore").synapsesql("wh_fabric_de_series.fabric_de_series_037.person")


# In[8]:


df_input.write.mode("append").synapsesql("wh_fabric_de_series.fabric_de_series_037.person")


# In[9]:


df_input.write.mode("overwrite").synapsesql("wh_fabric_de_series.fabric_de_series_037.person")


# #

# #

# #

# #

# ### Write data across workspaces
# ```
# df.write.option(Constants.WorkspaceId, "<workspace id>").mode(<mode>).synapsesql("<warehouse name>.<schema name>.<table or view name>")
# ```

# In[10]:


df_input.write.option(Constants.WorkspaceId, "ccf8c8e3-e8c4-4e4d-b59f-b60d31dbbaff").mode("overwrite").synapsesql("wh_dp700.dbo.person")


# #

# #

# #

# #

# #

# #

# ## Reading data

# ### Reading data within the same workspace
# **Syntax:**
# ```
# df = spark.read.synapsesql("<warehouse/lakehouse name>.<schema name>.<table or view name>")
# ```

# In[11]:


df_output = spark.read.synapsesql("wh_fabric_de_series.fabric_de_series_037.person")
display(df_output)


# In[12]:


df_output = spark.read.synapsesql("wh_fabric_de_series.fabric_de_series_037.person").filter("id == '2'")
display(df_output)


# #

# #

# #

# #

# #

# ### Reading data across workspaces
# **Syntax for Lakehouse T-SQL endpoint:**
# ```
# df = spark.read.option(Constants.WorkspaceId, "<workspace id>").synapsesql("<lakehouse name>.<schema name>.<table or view name>")
# df = spark.read.option(Constants.WorkspaceId, "<workspace id>").option(Constants.LakehouseId, "<lakehouse item id>").synapsesql("<lakehouse name>.<schema name>.<table or view name>")
# ```
# **Syntax For Warehouse:**
# ```
# df = spark.read.option(Constants.WorkspaceId, "<workspace id>").synapsesql("<warehouse name>.<schema name>.<table or view name>")
# df = spark.read.option(Constants.WorkspaceId, "<workspace id>").option(Constants.DatawarehouseId, "<warehouse item id>").synapsesql("<warehouse name>.<schema name>.<table or view name>")
# ```

# In[13]:


df_output = spark.read.option(Constants.WorkspaceId, "ccf8c8e3-e8c4-4e4d-b59f-b60d31dbbaff").synapsesql("wh_dp700.dbo.person")
display(df_output)

