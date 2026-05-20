# main.py — Your first Python program on Azure VM

import requests

def get_public_ip():
    """Gets the public IP of this Azure VM"""
    response = requests.get("https://api.ipify.org?format=json")
    data = response.json()
    return data["ip"]

def greet(name):
    """Simple greeting function"""
    return f"Hello, {name}! Your Python setup is working perfectly."

def add_numbers(a, b):
    """Adds two numbers"""
    return a + b

if __name__ == "__main__":
    # Test 1 - Greeting
    print("=" * 40)
    print(greet("Ramesh"))

    # Test 2 - Math
    result = add_numbers(10, 20)
    print(f"10 + 20 = {result}")

    # Test 3 - Internet request
    print("Fetching your Azure VM public IP...")
    ip = get_public_ip()
    print(f"Your Azure VM Public IP: {ip}")
    print("=" * 40)
    print("Setup complete! You are ready to code.")