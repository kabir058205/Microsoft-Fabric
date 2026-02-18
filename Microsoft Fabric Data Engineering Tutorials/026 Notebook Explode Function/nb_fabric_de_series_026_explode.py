#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_026_explode
# 
# New notebook

# In[1]:


df_1 = spark.sql('''
SELECT 1 AS id, array(10, 20, 30) AS values UNION ALL
SELECT 2 AS id, array(40, 50) AS values UNION ALL
SELECT 3 AS id, array(60, 70, 80, 90) AS values;
''')
df_1.createOrReplaceTempView("df_1_view")


# In[2]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT *
# FROM df_1_view


# In[3]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT 
# id
# ,EXPLODE(values) AS value
# FROM df_1_view


# In[4]:


df_2 = spark.sql('''
SELECT 1 AS id, 'John' AS name, array(array(10, 20), array(30, 40)) AS nested_values UNION ALL
SELECT 2 AS id, 'Jane' AS name, array(array(50, 60), array(70)) AS nested_values UNION ALL
SELECT 3 AS id, 'Mike' AS name, array(array(80), array(90, 100)) AS nested_values;
''')
df_2.createOrReplaceTempView("df_2_view")


# In[5]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT *
# FROM df_2_view


# In[6]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT
# id
# ,name, EXPLODE(nested_values) AS values
# FROM df_2_view;


# In[7]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT
# id
# ,name
# ,EXPLODE(values) AS value
# FROM (
#   SELECT
#   id
#   ,name
#   ,EXPLODE(nested_values) AS values
#   FROM df_2_view
# );


# In[9]:


import pyspark.sql.functions as F

# Sample data with arrays
data = [
    (1, [10, 20, 30]),
    (2, [40, 50]),
    (3, [60, 70, 80])
]

# Create a DataFrame
df = spark.createDataFrame(data, ["id", "values"])

# Display the original DataFrame
display(df)

# Use explode to flatten the array
exploded_df = df.select("id", F.explode("values").alias("value"))

# Display the exploded DataFrame
display(exploded_df)

