import requests

BASE_URL = "http://localhost:8000/api"

# 1. Create Providers
p1_res = requests.post(f"{BASE_URL}/providers", json={
    "name": "MockCheapProvider",
    "base_url": "http://localhost:8001/v1",
    "api_key": "cheap-key"
})
print(p1_res.text)
p1 = p1_res.json()

p2_res = requests.post(f"{BASE_URL}/providers", json={
    "name": "MockAdvancedProvider",
    "base_url": "http://localhost:8002/v1",
    "api_key": "advanced-key"
})
p2 = p2_res.json()

print("Providers:", p1, p2)

# 2. Create Models
m1 = requests.post(f"{BASE_URL}/models", json={
    "name": "cheap-model",
    "provider_id": p1["id"],
    "provider_model_name": "mock-cheap"
}).json()

m2 = requests.post(f"{BASE_URL}/models", json={
    "name": "advanced-model",
    "provider_id": p2["id"],
    "provider_model_name": "mock-advanced"
}).json()

print("Models:", m1, m2)

# 3. Create Project
proj = requests.post(f"{BASE_URL}/projects", json={
    "name": "Test Project"
}).json()

print("Project:", proj)
print("API KEY TO USE:", proj["api_key"])

# 4. Create Routing Policies
# Short input -> cheap model
pol1 = requests.post(f"{BASE_URL}/routing-policies", json={
    "project_id": proj["id"],
    "requested_model": "auto",
    "min_input_length": 0,
    "max_input_length": 50,
    "target_model_id": m1["id"],
    "fallback_model_id": m2["id"]
}).json()

# Long input -> advanced model
pol2 = requests.post(f"{BASE_URL}/routing-policies", json={
    "project_id": proj["id"],
    "requested_model": "auto",
    "min_input_length": 51,
    "max_input_length": 999999,
    "target_model_id": m2["id"],
    "fallback_model_id": m1["id"] # Fallback to cheap if advanced fails
}).json()

print("Policies:", pol1, pol2)

# Save the API key to a file for later testing
with open("test_api_key.txt", "w") as f:
    f.write(proj["api_key"])
