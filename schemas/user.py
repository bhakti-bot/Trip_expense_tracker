from database import users_collection

def create_user(user_data):
    result = users_collection.insert_one(user_data)
    return str(result.inserted_id)