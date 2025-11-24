import requests
import random
import string

# Base URL of your running Flask server
BASE_URL = "http://127.0.0.1:5000/api/v1"

def generate_random_email():
    """Generates a random email to avoid 'User already exists' errors."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"test_{random_str}@example.com"

def run_tests():
    print("--- 🚀 STARTING API TESTS ---")
    
    # 1. REGISTER
    email = generate_random_email()
    password = "securePassword123"
    print(f"\n1. Registering user: {email}...")
    reg_response = requests.post(f"{BASE_URL}/auth/register", json={
        "email": email,
        "password": password
    })
    print(f"   Status: {reg_response.status_code}")
    print(f"   Response: {reg_response.json()}")

    # 2. LOGIN
    print(f"\n2. Logging in...")
    login_response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": email,
        "password": password
    })
    
    if login_response.status_code != 200:
        print("   ❌ Login Failed! Aborting tests.")
        return

    # Extract the token
    token = login_response.json().get('token')
    print(f"   ✅ Login Successful! Token received.")
    
    # Set headers for authenticated requests
    headers = {"Authorization": f"Bearer {token}"}

    # 3. CREATE TASK
    print(f"\n3. Creating a new task...")
    task_payload = {"title": "Finish backend assignment", "description": "Write code and test APIs"}
    create_res = requests.post(f"{BASE_URL}/tasks/", json=task_payload, headers=headers)
    print(f"   Status: {create_res.status_code}")
    print(f"   Response: {create_res.json()}")
    
    task_id = create_res.json().get('task_id')

    # 4. GET TASKS
    print(f"\n4. Fetching tasks...")
    get_res = requests.get(f"{BASE_URL}/tasks/", headers=headers)
    print(f"   Status: {get_res.status_code}")
    print(f"   Tasks Found: {get_res.json()}")

    # 5. UPDATE TASK
    if task_id:
        print(f"\n5. Updating Task ID {task_id}...")
        update_payload = {"status": "in-progress", "title": "Finish backend assignment (Updated)"}
        update_res = requests.put(f"{BASE_URL}/tasks/{task_id}", json=update_payload, headers=headers)
        print(f"   Status: {update_res.status_code}")
        print(f"   Response: {update_res.json()}")

    # 6. DELETE TASK
    if task_id:
        print(f"\n6. Deleting Task ID {task_id}...")
        del_res = requests.delete(f"{BASE_URL}/tasks/{task_id}", headers=headers)
        print(f"   Status: {del_res.status_code}")
        print(f"   Response: {del_res.json()}")
        
    print("\n--- ✅ TESTS COMPLETED ---")

if __name__ == "__main__":
    run_tests()