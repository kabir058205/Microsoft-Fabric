#!/usr/bin/env python
# coding: utf-8

# ##  nb_fabric_de_series_029_fetch_data_from_api
# 
# New notebook

# In[1]:


import requests
response = requests.get("https://pokeapi.co/api/v2/pokemon")
print(type(response))
print(response)


# In[2]:


import requests
response = requests.get("https://pokeapi.co/api/v2/pokemon")
print(type(response.json()))
print(response.json())


# In[3]:


import requests
response = requests.get("https://pokeapi.co/api/v2/pokemon?offset=0&limit=1302")
print(response.json())


# In[4]:


import requests
import os
import json
response = requests.get("https://pokeapi.co/api/v2/pokemon?offset=0&limit=1302")
data = response.json()

lakehouse_path = "/lakehouse/default/Files/fabric_de_series_029"

# Ensure the folder exists by creating the directory (automatically handles missing directories)
os.makedirs(lakehouse_path, exist_ok=True)

with open(f"{lakehouse_path}/pokemon.json", "w") as f:
        f.write(json.dumps(data["results"]))


# In[5]:


df = spark.read.option("multiline", "true").json("Files/fabric_de_series_029/pokemon.json")
display(df)


# In[6]:


import requests
import os
import json
from datetime import datetime

# Get the current timestamp in the yyyyMMddThhmmssZ format
current_timestamp = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')

lakehouse_base_path = "/lakehouse/default/Files/fabric_de_series_029"

base_url = "https://pokeapi.co/api/v2/"
endpoint = "pokemon"
url = base_url + endpoint

# Start with the initial URL
next_url = url

i = 0

# Folder path in the lakehouse
root_folder = f"{lakehouse_base_path}/{endpoint}/{current_timestamp}/"
# Ensure the folder exists by creating the directory (automatically handles missing directories)
os.makedirs(root_folder, exist_ok=True)


# Loop until 'next' is None (no more pages)
while next_url:
    print(f"Endpoint {endpoint} API call index: {i}")
    
    # Make the API call
    response = requests.get(next_url)
    data = response.json()

    # Write results to Lakehouse Files
    with open(f"{lakehouse_base_path}/{endpoint}/{current_timestamp}/{endpoint}_{i}.json", "w") as f:
        f.write(json.dumps(data["results"]))
    
    # Update the URL to the next page
    next_url = data['next']
    
    i += 1

print(f"All {endpoint} pages processed!")


# In[7]:


import requests
import os
import json
from datetime import datetime


# Get the current timestamp in the yyyyMMddThhmmssZ format
current_timestamp = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')

lakehouse_base_path = "/lakehouse/default/Files/fabric_de_series_029"

base_url = "https://pokeapi.co/api/v2/"
endpoint_list = ["pokemon","berry"]

for endpoint in endpoint_list:
    url = base_url + endpoint

    # Start with the initial URL
    next_url = url

    i = 0

    # Folder path in the lakehouse
    root_folder = f"{lakehouse_base_path}/{endpoint}/{current_timestamp}/"
    # Ensure the folder exists by creating the directory (automatically handles missing directories)
    os.makedirs(root_folder, exist_ok=True)


    # Loop until 'next' is None (no more pages)
    while next_url:
        print(f"Endpoint {endpoint} API call index: {i}")
        
        # Make the API call
        response = requests.get(next_url)
        data = response.json()

        # Write results to Lakehouse Files
        with open(f"{lakehouse_base_path}/{endpoint}/{current_timestamp}/{endpoint}_{i}.json", "w") as f:
            f.write(json.dumps(data["results"]))
        
        # Update the URL to the next page
        next_url = data['next']
        
        i += 1

    print(f"All {endpoint} pages processed!")


# In[8]:


df = spark.read.option("multiline", "true").json(f"Files/fabric_de_series_029/berry/{current_timestamp}/berry_*.json")
display(df)

