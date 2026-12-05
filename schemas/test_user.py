from user import create_user

user_data = {
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "password": "hashed_password_example"
}

user_id = create_user(user_data)

print("User added successfully!")
print("User ID:", user_id)