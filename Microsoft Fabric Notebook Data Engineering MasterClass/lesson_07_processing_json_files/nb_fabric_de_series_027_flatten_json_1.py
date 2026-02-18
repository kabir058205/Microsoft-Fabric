#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_027_flatten_json_1
# 
# New notebook

# In[2]:


df_zoo_raw = spark.read.option("multiline", "true").json("Files/fabric_de_series_027/zoo.json")
df_zoo_raw.createOrReplaceTempView("df_zoo_raw_view")


# In[3]:


display(spark.sql("""
select *
from df_zoo_raw_view
"""))


# In[4]:


display(spark.sql("""
select explode(zoo) as zoo
from df_zoo_raw_view
"""))


# In[5]:


display(spark.sql("""
select a.zoo.*
from (
    select explode(zoo) as zoo
    from df_zoo_raw_view
) as a
"""))


# In[6]:


# zoo
display(spark.sql("""
select
a.zoo.zoo_id as zoo_id
,a.zoo.country as country
,a.zoo.city as city
from (
    select explode(zoo) as zoo
    from df_zoo_raw_view
) as a
"""))


# In[7]:


display(spark.sql("""
select
explode(a.zoo.animals)
from (
    select explode(zoo) as zoo
    from df_zoo_raw_view
) as a
"""))


# In[9]:


display(spark.sql("""
select
b.zoo_id as zoo_id
,b.animals.*
from (
    select
    a.zoo.zoo_id
    ,explode(a.zoo.animals) as animals
        from (
            select explode(zoo) as zoo
            from df_zoo_raw_view
        ) as a
) as b
"""))


# In[11]:


# zoo_animals
display(spark.sql("""
select
b.zoo_id as zoo_id
,b.animals.animal_id as animal_id
,b.animals.name as name
,b.animals.species as species
,b.animals.characteristics.diet as characteristics_diet
,b.animals.characteristics.lifespan.average_years as characteristics_lifespan_average_years
,b.animals.characteristics.lifespan.in_wild as characteristics_lifespan_in_wild
,b.animals.characteristics.lifespan.in_captivity as characteristics_lifespan_in_captivity
,b.animals.characteristics.weight_kg.male as characteristics_weight_kg_male
,b.animals.characteristics.weight_kg.female as characteristics_weight_kg_female
from (
    select
    a.zoo.zoo_id
    ,explode(a.zoo.animals) as animals
        from (
            select explode(zoo) as zoo
            from df_zoo_raw_view
        ) as a
) as b
"""))


# In[12]:


# zoo_animals_characteristics_habitat
display(spark.sql("""
select
b.animals.animal_id as animal_id
,explode(b.animals.characteristics.habitat) as characteristics_habitat
from (
    select
    a.zoo.zoo_id
    ,explode(a.zoo.animals) as animals
        from (
            select explode(zoo) as zoo
            from df_zoo_raw_view
        ) as a
) as b
"""))

