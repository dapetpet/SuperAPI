import requests

with open("test_api_key.txt", "r") as f:
    api_key = f.read().strip()

print(f"Using API Key: {api_key}")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# 1. Short text -> cheap model
print("\n--- Test 1: Short Text (should go to cheap model) ---")
res1 = requests.post("http://localhost:8000/v1/chat/completions", json={
    "model": "auto",
    "messages": [{"role": "user", "content": "hi"}]
}, headers=headers)
print(res1.status_code)
print(res1.text)

# 2. Long text -> advanced model (will fail and fallback to cheap model)
print("\n--- Test 2: Long Text (should go to advanced, fail, and fallback to cheap) ---")
long_text = "hello " * 50
res2 = requests.post("http://localhost:8000/v1/chat/completions", json={
    "model": "auto",
    "messages": [{"role": "user", "content": long_text}]
}, headers=headers)
print(res2.status_code)
print(res2.text)

# 3. Fetch Request Logs
print("\n--- Request Logs ---")
logs = requests.get("http://localhost:8000/api/logs", headers=headers).json()
for log in logs[:5]:
    print(log)

