
from urllib.parse import scheme_chars
from database import database, user_table
from passlib.context import CryptContext
import datetime
from jose import jwt,ExpiredSignatureError,JWTError
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer
pwd_context=CryptContext(schemes=["bcrypt"])
SECRET_KEY="vcshdvbdc@1334vdbvs%#%3853"
ALGORITHM="HS256"
oauth2scheme=OAuth2PasswordBearer(tokenUrl="login")

async def get_user(email: str):
    query = user_table.select().where(
        user_table.c.email == email
    )

    user = await database.fetch_one(query)

    return user
async def get_password_hash(password:str)-> str:
    return pwd_context.hash(password)
async def verify_password(plain_password:str,hash_password:str)-> bool:
    return pwd_context.verify(plain_password,hash_password)    
async def create_access_token(email:str):
    expire=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(minutes=30)
    jwt_data={"sub":email,"exp":expire}
    encoded_jwt=jwt.encode(jwt_data,key=SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
async def authenticate_user(email:str,password:str):
    user=await get_user(email)
    if not user:
        raise HTTPException(status_code=401,detail="user not found please register")
    if not await verify_password(password,user.password):
        raise HTTPException(status_code=401,detail="password incorrect ! try again ")    
    return user
async def get_current_user(token:str):
    try:
        payload=jwt.decode(token,key=SECRET_KEY,algorithms=[ALGORITHM])
        email=payload.get("sub")
    except ExpiredSignatureError as e:
        raise HTTPException(status_code=401,detail="token was expired") from e
    except JWTError as e:
                raise HTTPException(status_code=401,detail="invalid token , please login again") from e    
    user=await get_user(email=email)
    if user is None:
                raise HTTPException(status_code=401,detail="user not found")
    return user                         