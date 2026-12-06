from database.connection import get_db

async def create_user(user_data):
    
    db= get_db()

    
    print("Database:", db.name)
    print("Inserting user...")
    result = await db["users"].insert_one(user_data)

    print("Inserted ID:", result.inserted_id)
    print("Acknowledged:", result.acknowledged)

    return str(result.inserted_id)