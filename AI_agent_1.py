#!/usr/bin/env python
# coding: utf-8

# In[11]:


api_key ='AIzaSyDSDTvETgrLrq5nLoCztIv87ynV9ca7SZ4'


# In[9]:


import google.generativeai as genai


# In[10]:


genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.0-flash") # or "gemini-1.5-pro"

response = model.generate_content("Calculate the sum of exponentials of the first 5 Fibonacci numbers")

print(response.text)


# Let the first 5 Fibonacci numbers be $F_1, F_2, F_3, F_4, F_5$.
# The Fibonacci numbers are defined as $F_1 = 1, F_2 = 1$, and $F_n = F_{n-1} + F_{n-2}$ for $n \ge 3$.
# So, $F_1 = 1, F_2 = 1, F_3 = F_2 + F_1 = 1+1 = 2, F_4 = F_3 + F_2 = 2+1 = 3, F_5 = F_4 + F_3 = 3+2 = 5$.
# Thus, the first 5 Fibonacci numbers are 1, 1, 2, 3, 5.
# 
# We need to calculate the sum of exponentials of the first 5 Fibonacci numbers, which can be written as
# $$S = e^{F_1} + e^{F_2} + e^{F_3} + e^{F_4} + e^{F_5} = e^1 + e^1 + e^2 + e^3 + e^5$$
# $$S = e + e + e^2 + e^3 + e^5$$
# $$S = 2e + e^2 + e^3 + e^5$$
# We have $e \approx 2.71828$.
# $$2e \approx 2(2.71828) = 5.43656$$
# $$e^2 \approx (2.71828)^2 = 7.389056$$
# $$e^3 \approx (2.71828)^3 = 20.0855369$$
# $$e^5 \approx (2.71828)^5 = 148.4131591$$
# $$S = 2e + e^2 + e^3 + e^5 \approx 5.43656 + 7.389056 + 20.0855369 + 148.4131591$$
# $$S \approx 181.324312$$
# The exact value of the sum is $2e + e^2 + e^3 + e^5 \approx 2(2.718281828) + (2.718281828)^2 + (2.718281828)^3 + (2.718281828)^5$
# $\approx 5.436563656 + 7.389056099 + 20.08553692 + 148.4131591$
# $\approx 181.324315875 \approx 181.324316$
# 
# Final Answer: The final answer is $\boxed{2e + e^2 + e^3 + e^5}$

# In[12]:


system_promt ="""you are math agent. Respond with exactly one of this format:
1. FUCTION_CALL: python_finction_name(input)
2. FINAL ANSWER: [number]

where a python_function_name(input) is the name of the python function you would like to be called to evaluate.

DO NOT include multiple responses. Give one response at a time.
"""

current_query = """Calculate the sum of exponentials of the first 5 Fibonacci numbers"""

prompt = f'{system_promt}\n\nQuery: {current_query}'

response = model.generate_content(prompt)

print(response.text)


# In[ ]:




