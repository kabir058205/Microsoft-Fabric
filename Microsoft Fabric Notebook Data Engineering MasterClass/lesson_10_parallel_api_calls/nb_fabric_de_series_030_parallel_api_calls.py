#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_de_series_030_parallel_api_calls
# 
# New notebook

# In[1]:


def testing(some_value):
    print(f"processing {some_value}")

testing("abc")


# In[2]:


import time

def testing(some_value):
    time.sleep(1.5)
    print(f"processing {some_value}")

some_value_list = ["a","b","c","d","e","f"]

for some_value in some_value_list:
    testing(some_value)


# In[10]:


from concurrent.futures import ThreadPoolExecutor
import time

def parallel_testing(some_value):
    time.sleep(1.5)
    print(f"processing {some_value}")


some_value_list = ["a","b","c","d","e","f"]

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = {executor.submit(parallel_testing, some_value): some_value for some_value in some_value_list}


# In[11]:


from concurrent.futures import ThreadPoolExecutor
import time

def parallel_testing(some_value):
    time.sleep(1.5)
    print(f"processing {some_value}")
    if some_value == "d":
        raise ValueError(f"An error occurred while processing '{some_value}'")

some_value_list = ["a", "b", "c", "d", "e", "f"]

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = {executor.submit(parallel_testing, some_value): some_value for some_value in some_value_list}


# In[12]:


from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def parallel_testing(some_value):
    time.sleep(1.5)
    print(f"processing {some_value}")
    if some_value == "d":
        raise ValueError(f"an error occurred while processing '{some_value}'")
    return f"completed {some_value}"

some_value_list = ["a", "b", "c", "d", "e", "f"]

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = {executor.submit(parallel_testing, some_value): some_value for some_value in some_value_list}

print("*******************")
print("RESULT:")
print("*******************")
failed = []
for future in as_completed(futures):
    some_value = futures[future]
    try:
        result = future.result()
    except Exception as e:
        fail = f"{some_value}: {e}"
        failed.append(fail)

if failed:
    print("THESE FAILED WITH THESE ERROR MESSAGES:")
    for fail in failed:
        print(fail)
    raise ValueError(f"{len(failed)} error(s) occurred while processing")
else:
    print("NO FAILURES DURING PROCESSING")


# In[13]:


import requests
import os
import json
from datetime import datetime


# Get the current timestamp in the yyyyMMddThhmmssZ format
current_timestamp = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')

lakehouse_base_path = "/lakehouse/default/Files/fabric_de_series_030"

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


# In[16]:


import requests
import os
import json
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# Get the current timestamp in the yyyyMMddThhmmssZ format
current_timestamp = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
lakehouse_base_path = "/lakehouse/default/Files/fabric_de_series_030"
base_url = "https://pokeapi.co/api/v2/"
endpoint_list = ["pokemon", "berry"]

# Function to process each endpoint
def process_endpoint(endpoint):
    url = base_url + endpoint
    next_url = url
    i = 0

    # Folder path in the lakehouse
    root_folder = f"{lakehouse_base_path}/{endpoint}/{current_timestamp}/"
    os.makedirs(root_folder, exist_ok=True)

    while next_url:
        print(f"Endpoint {endpoint} API call index: {i}")
        
        try:
            # Make the API call
            response = requests.get(next_url)
            response.raise_for_status()  # Raise an error for bad status codes
            data = response.json()

            # Write results to Lakehouse Files
            with open(f"{root_folder}/{endpoint}_{i}.json", "w") as f:
                f.write(json.dumps(data["results"]))

            # Update the URL to the next page
            next_url = data.get('next')
            i += 1

        except Exception as e:
            raise ValueError(f"An error occurred while processing {endpoint} at index {i}: {e}")

    return f"All {endpoint} pages processed!"

# Run endpoints in parallel and handle errors
with ThreadPoolExecutor(max_workers=len(endpoint_list)) as executor:
    futures = {executor.submit(process_endpoint, endpoint): endpoint for endpoint in endpoint_list}

print("*******************")
print("RESULT:")
print("*******************")
failed = []
for future in as_completed(futures):
    endpoint = futures[future]
    try:
        result = future.result()
        print(result)
    except Exception as e:
        fail = f"{endpoint}: {e}"
        failed.append(fail)

if failed:
    print("THESE FAILED WITH THESE ERROR MESSAGES:")
    for fail in failed:
        print(fail)
    raise ValueError(f"{len(failed)} error(s) occurred while processing")
else:
    print("NO FAILURES DURING PROCESSING")

