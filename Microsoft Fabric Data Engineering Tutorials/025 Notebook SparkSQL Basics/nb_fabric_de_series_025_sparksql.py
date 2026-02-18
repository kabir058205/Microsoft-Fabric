#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_025_sparksql
# 
# New notebook

# In[4]:


spark.sql("CREATE SCHEMA IF NOT EXISTS fabric_de_series_025")
df_movies = spark.read.format("csv").option("header","true").option("quote", "\"").option("escape", "\"").load("Files/fabric_de_series_025/imdb_top_1000.csv")
df_movies.write.mode("overwrite").format("delta").saveAsTable("fabric_de_series_025.imdb_top_1000")


# In[6]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT
# Series_Title AS title,
# CAST(IMDB_Rating AS DOUBLE) AS rating
# FROM fabric_de_series_025.imdb_top_1000
# WHERE CAST(IMDB_Rating AS DOUBLE) >= 9.0
# ORDER BY rating DESC


# In[7]:


df_1 = spark.sql("SELECT Series_Title AS title, CAST(IMDB_Rating AS DOUBLE) AS rating FROM fabric_de_series_025.imdb_top_1000 WHERE CAST(IMDB_Rating AS DOUBLE) >= 9.0 ORDER BY rating DESC")
display(df_1)


# In[9]:


df_2 = spark.sql('''
SELECT
Series_Title AS title,
CAST(IMDB_Rating AS DOUBLE) AS rating
FROM fabric_de_series_025.imdb_top_1000
WHERE CAST(IMDB_Rating AS DOUBLE) >= 9.0
ORDER BY rating DESC
''')
display(df_2)


# In[12]:


df_2 = spark.sql('''
SELECT
Series_Title AS title,
CAST(IMDB_Rating AS DOUBLE) AS rating
FROM fabric_de_series_025.imdb_top_1000
WHERE CAST(IMDB_Rating AS DOUBLE) >= 9.0
ORDER BY rating DESC
''')
df_2.createOrReplaceTempView("df_2_view")


# In[13]:


# The command is not a standard IPython magic command. It is designed for use within Fabric notebooks only.
# %%sql
# SELECT *
# FROM df_2_view

