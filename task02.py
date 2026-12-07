
import csv
import json
import os
import requests
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("API_KEY")

# Read employees.csv
employees = []

with open("employees.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(line for line in file if line.strip())

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

# Write employees.json
with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)

# Write high_earners.csv
high_earners = [emp for emp in employees if emp["salary"] > 50000]

with open("high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")


# GET API users
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )
    response.raise_for_status()

    users = response.json()

    # Print first 3 users
    for user in users[:3]:
        print(user["id"], "-", user["name"], "-", user["email"])

    # Read nested JSON using get()
    user_details = []

    for user in users:
        details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }
        user_details.append(details)

    # Save users.json
    with open("users.json", "w") as file:
        json.dump(user_details, file, indent=4)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)


# Check 404 error
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")
