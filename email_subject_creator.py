# Step 1: Create your prompts
system_prompt = "you are a helpful assistant that can find an appropriate subject for a given email"
user_prompt = """
read the following email and find an appropriate subject for it
email: {Dear Customer,



We wish to inform you of an important update to UPI cash withdrawals made at ATMs.



Effective 1 April 2026:

UPI cash withdrawals at ATMs will be included as part of your monthly free ATM transaction limit.
Once the free limit is exhausted, a fee of Rs. 23 + taxes per withdrawal will apply.
This update is in line with our commitment to maintaining transparent and consistent transaction charges.



If you need further clarification, please visit the HDFC Bank website or contact your nearest branch.


Warm regards,

HDFC Bank}
"""

# Step 2: Make the messages list
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
]

# Step 3: Call OpenAI
response = openai.chat.completions.create(model="llama3.2", messages=messages)

# Step 4: Print the result
print(response.choices[0].message.content)

