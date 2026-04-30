import json
import random
from openai import OpenAI

client = OpenAI()

# ------------------ AI TEST GENERATOR ------------------

prompt = """
Generate exactly 3 test cases for a login system.

Return ONLY valid JSON.

Format:
[
  {
    "test_name": "string",
    "steps": "string",
    "expected_result": "string"
  }
]
"""

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{"role": "user", "content": prompt}],
    temperature=0.2,
    max_tokens=200
)

output = response.choices[0].message.content.strip()

# Clean markdown if present
if output.startswith("```"):
    output = output.replace("```json", "").replace("```", "").strip()

data = json.loads(output)

print("========== GENERATED TEST CASES ==========\n")
for t in data:
    print(t)

# ------------------ EXECUTOR ------------------

print("\n========== EXECUTION RESULTS ==========\n")

results = []

for test in data:
    status = random.choice(["PASS", "FAIL"])  # replace later with real testing

    result = {
        "test_name": test["test_name"],
        "status": status
    }

    results.append(result)

    print(f"Test: {test['test_name']}")
    print(f"Status: {status}\n")

# ------------------ LOG ANALYZER ------------------

print("\n========== FAILURE ANALYSIS ==========\n")

for r in results:
    if r["status"] == "FAIL":

        prompt = f"Test case '{r['test_name']}' failed. Give one short reason."

        try:
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                max_tokens=40
            )

            reason = response.choices[0].message.content.strip()

            print(f"Test: {r['test_name']}")
            print(f"Reason: {reason}\n")

        except Exception:
            print(f"Test: {r['test_name']}")
            print("Reason: Analysis unavailable\n")