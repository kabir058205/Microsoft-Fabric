#!/usr/bin/env python
# coding: utf-8

# ## Notebook 23
# 
# New notebook

# # Markdown cell example here!
# Some documentation here about this example notebook!

# In[ ]:


-- Welcome to your new notebook
-- Type here in the cell editor to add code!


# In[1]:


SELECT TOP (100) [FILM],
			[YEAR],
			[RATING]
FROM [wh_fabric_de_series].[fabric_de_series_019].[movies]


# In[2]:


SELECT TOP (100) [Poster_Link],
			[Series_Title],
			[Released_Year],
			[Certificate],
			[Runtime],
			[Genre],
			[IMDB_Rating],
			[Overview],
			[Meta_score],
			[Director],
			[Star1],
			[Star2],
			[Star3],
			[Star4],
			[No_of_Votes],
			[Gross]
FROM [lh_fabric_de_series_02].[fabric_de_series_025].[imdb_top_1000]


# In[6]:


SELECT TOP (100) [FILM],
			[YEAR],
			[RATING]
FROM [wh_fabric_de_series].[fabric_de_series_019].[movies]

SELECT TOP (100) [Poster_Link],
			[Series_Title],
			[Released_Year],
			[Certificate],
			[Runtime],
			[Genre],
			[IMDB_Rating],
			[Overview],
			[Meta_score],
			[Director],
			[Star1],
			[Star2],
			[Star3],
			[Star4],
			[No_of_Votes],
			[Gross]
FROM [lh_fabric_de_series_02].[fabric_de_series_025].[imdb_top_1000]


# In[13]:


DECLARE @VAR1 VARCHAR(100) = 'ABC';
SELECT @VAR1;


# In[9]:


SELECT @VAR1;


# In[14]:


SELECT
[FILM]
[YEAR]("")
[RATING]("")
'[wh_fabric_de_series].[fabric_de_series_019].[movies]'("AS", "[DATA_SOURCE]")
FROM [wh_fabric_de_series].[fabric_de_series_019].[movies]
UNION ALL
SELECT
[Series_Title] AS [FILM]
[Released_Year]("AS", "[YEAR]")
[IMDB_Rating]("AS", "[RATING]")
'[lh_fabric_de_series_02].[fabric_de_series_025].[imdb_top_1000]'("AS", "[DATA_SOURCE]")
FROM [lh_fabric_de_series_02].[fabric_de_series_025].[imdb_top_1000]
WHERE Series_Title like 'The Lord of the Rings%'


# In[15]:


SELECT TOP (100) [FILM],
			[YEAR],
			[RATING],
			[DATA_SOURCE]
FROM [wh_fabric_de_series].[dbo].[view1_test]

