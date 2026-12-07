#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 

# 

# In[1]:


import pandas as pd
import numpy as np

df = pd.read_csv("../data/employees.csv")
df.head()


# In[ ]:





# ## Employee Summary

# 

# In[2]:


df.info()
df.describe()


# ## Department Analysis

# In[3]:


df.groupby("department")["salary"].mean()


# ## Chennai Employees

# In[4]:


df[df["city"] == "Chennai"]


# ## Execution Time

# In[5]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')

