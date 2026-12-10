
from fastapi import APIRouter, HTTPException
from models.users import Userinput
from security import get_user,get_password_hash,verify_password,authenticate_user,create_access_token
from database import database, user_table

router = APIRouter()


@router.post("/register", status_code=201)
async def register(user: Userinput):

    # Check whether the email already exists
    existing_user = await get_user(user.email)

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists. Please login."
        )
    hashed_password=await get_password_hash(user.password)


    # Insert new user into the database
    query = user_table.insert().values(
        email=user.email,
        password=hashed_password
    )

    await database.execute(query)

    return {
        "success": True,
        "message": "User created successfully"
    }
@router.post("/login")
async def login(user:Userinput):
    user=await authenticate_user(user.email,user.password)
    access_token=await create_access_token(user.email)
    return {"access_token": access_token,"token_type":"bearer"}