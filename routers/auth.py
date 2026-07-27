from fastapi import FastAPI, APIRouter


router = APIRouter()
 

@router.get('/auth')
async def read_all():
    return {"user": "yoyoyoy"}



