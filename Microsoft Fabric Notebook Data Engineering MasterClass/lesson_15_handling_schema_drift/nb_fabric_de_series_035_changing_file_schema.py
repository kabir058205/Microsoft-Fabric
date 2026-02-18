#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_035_changing_file_schema
# 
# New notebook

# In[1]:


# Preparations
source_path_prefix = "Files/fabric_de_series_035/source"
spark.sql("CREATE SCHEMA IF NOT EXISTS fabric_de_series_035")
spark.sql("DROP TABLE IF EXISTS fabric_de_series_035.person")


# In[2]:


# Reading person_1.json
df_person_1_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_1.json")
display(df_person_1_raw)


# In[3]:


# Reading person_1.json and writing the data to a table
df_person_1_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_1.json")
df_person_1_raw.write.mode("overwrite").saveAsTable("fabric_de_series_035.person")
df_person_table = spark.read.table("fabric_de_series_035.person")
display(df_person_table)


# In[5]:


# Reading person_2.json
df_person_2_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_2.json")
display(df_person_2_raw)


# In[6]:


# Reading person_2.json and appending the data to a same table with person_1.json data
df_person_2_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_2.json")
df_person_2_raw.write.mode("append").saveAsTable("fabric_de_series_035.person")
df_person_table = spark.read.table("fabric_de_series_035.person")
display(df_person_table)


# In[7]:


# Reading person_2.json and appending the data to a same table with person_1.json data with mergeSchema option
df_person_2_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_2.json")
df_person_2_raw.write.mode("append").option("mergeSchema", "true").saveAsTable("fabric_de_series_035.person")
df_person_table = spark.read.table("fabric_de_series_035.person")
display(df_person_table)


# In[8]:


# Reading person_3.json
df_person_3_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_3.json")
display(df_person_3_raw)


# In[9]:


# Reading person_3.json and appending the data to a same table with person_1.json and person_2.json data
df_person_3_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_3.json")
df_person_3_raw.write.mode("append").saveAsTable("fabric_de_series_035.person")
df_person_table = spark.read.table("fabric_de_series_035.person")
display(df_person_table)


# In[11]:


# Reading person_*.json using a wildcard
df_person_wc_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_*.json")
display(df_person_wc_raw)


# In[12]:


# Reading person_*.json using a wildcard and printing the file schema
df_person_wc_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_*.json")
df_person_wc_raw.schema


# In[14]:


# Enforcing the schema while reading person_1.json file
from pyspark.sql.types import *
schema = StructType([
StructField('age', LongType(), True),
StructField('gender', StringType(), True),
StructField('id', LongType(), True),
StructField('name', StringType(), True)
])
df_person_1_raw = spark.read.option("multiline", "true").schema(schema).json(f"{source_path_prefix}/person_1.json")
display(df_person_1_raw)


# In[16]:


# Enforcing the schema while reading person_1.json file
from pyspark.sql.types import *
schema = StructType([
#StructField('age', LongType(), True),
StructField('gender', StringType(), True),
StructField('id', LongType(), True),
StructField('name', StringType(), True)
])
df_person_1_raw = spark.read.option("multiline", "true").schema(schema).json(f"{source_path_prefix}/person_1.json")
display(df_person_1_raw)


# In[17]:


# Schema as json
df_person_wc_raw = spark.read.option("multiline", "true").json(f"{source_path_prefix}/person_*.json")
df_person_wc_raw.schema.json()


# In[18]:


# Using the json schema
import json
schema_json = '''
{
	"fields": [
		{
			"metadata": {},
			"name": "age",
			"nullable": true,
			"type": "long"
		},
		{
			"metadata": {},
			"name": "gender",
			"nullable": true,
			"type": "string"
		},
		{
			"metadata": {},
			"name": "id",
			"nullable": true,
			"type": "long"
		},
		{
			"metadata": {},
			"name": "name",
			"nullable": true,
			"type": "string"
		}
	],
	"type": "struct"
}
'''
schema = StructType.fromJson(json.loads(schema_json))
print(schema)
df_person_1_raw = spark.read.option("multiline", "true").schema(schema).json(f"{source_path_prefix}/person_1.json")
display(df_person_1_raw)


# In[20]:


spark.sql("DROP TABLE IF EXISTS fabric_de_series_035.person")


# In[21]:


# Reading the configuration file
with open("/lakehouse/default/Files/fabric_de_series_035/config/person_config.json", "r") as file:
    config_list = json.load(file)
print(config_list)


# In[22]:


# Reading configuration file
with open("/lakehouse/default/Files/fabric_de_series_035/config/person_config.json", "r") as file:
    config_list = json.load(file)
print(config_list)

# Write data based on configuration to a lakehouse table
i = 1
len_config_list = len(config_list)
for config in config_list:
    print(f"PROCESSING FILE:\t{str(i)}/{str(len_config_list)}")
    print(f"SOURCE FILE NAME:\t{config['src_file']}")
    print(f"DESTINATION TABLE:\t{config['dst_table']}")
    print(f"USING WRITE MODE:\t{config['write_mode']}")
    df_raw = spark.read.option("multiline", "true").schema(StructType.fromJson(config['schema'])).json(f"{source_path_prefix}/{config['src_file']}")
    df_raw.write.mode(config['write_mode']).option("mergeSchema", "true").saveAsTable(f"fabric_de_series_035.{config['dst_table']}")
    print("*************************************")
    i += 1


# In[23]:


df_person_table = spark.read.table("fabric_de_series_035.person")
display(df_person_table)

