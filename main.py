# ------------------ OPENAI PART (DISABLED TO SAVE CREDITS) ------------------

# from openai import OpenAI
# import json

# client = OpenAI()

# prompt = """
# Generate exactly 3 test cases for a login system.

# Return ONLY valid JSON. No explanation, no extra text.

# Format:
# [
#   {
#     "test_name": "string",
#     "steps": "string",
#     "expected_result": "string"
#   }
# ]
# """

# response = client.chat.completions.create(
#     model="gpt-4.1-mini",
#     messages=[
#         {"role": "user", "content": prompt}
#     ],
#     temperature=0.2,
#     max_tokens=200
# )

# output = response.choices[0].message.content.strip()

# if output.startswith("```"):
#     output = output.replace("```json", "").replace("```", "").strip()

# data = json.loads(output)

# print("RAW OUTPUT:\n", output)
# print("\nPARSED JSON:\n", data)

# ------------------ ACTIVE PART (NO API USED) ------------------

import random

# Using previously generated test cases
data = [
  {
    "test_name": "Valid login with correct credentials",
    "steps": "Enter valid username and password, then click the login button.",
    "expected_result": "User is successfully logged in and redirected to the dashboard."
  },
  {
    "test_name": "Login attempt with incorrect password",
    "steps": "Enter valid username and incorrect password, then click the login button.",
    "expected_result": "Login fails and an error message 'Invalid username or password' is displayed."
  },
  {
    "test_name": "Login attempt with empty username and password fields",
    "steps": "Leave username and password fields empty and click the login button.",
    "expected_result": "Login fails and validation messages are displayed."
  }
]

print("TEST CASES:\n")
for t in data:
    print(t)

print("\nEXECUTION RESULTS:\n")

results = []

for test in data:
    status = random.choice(["PASS", "FAIL"])

    result = {
        "test_name": test["test_name"],
        "status": status
    }

    results.append(result)

# Print results
for r in results:
    print(r)

    # ------------------ LOG ANALYZER (API USED SMARTLY) ------------------

from openai import OpenAI

client = OpenAI()

print("\nFAILURE ANALYSIS:\n")

for r in results:
    if r["status"] == "FAIL":

        test_name = r["test_name"]

        prompt = f"Test case '{test_name}' failed. Give one short reason."

        try:
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
                max_tokens=40
            )

            analysis = response.choices[0].message.content.strip()

            print(f"Test: {test_name}")
            print(f"Reason: {analysis}\n")

        except Exception as e:
            print(f"Test: {test_name}")
            print("Reason: Could not analyze (API error)\n")