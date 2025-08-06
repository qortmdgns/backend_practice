from fastapi import FastAPI
from controller import items,users,admins

app = FastAPI()

app.include_router(items.router) #라우터를 메인 애플리케이션에 연결
app.include_router(users.router)
app.include_router(admins.router)
@app.get("/")
def read_root():
    return {"message": "Hello World"}