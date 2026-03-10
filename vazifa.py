from fastapi import  FastAPI
import uvicorn

app = FastAPI()
users = [
    {'id':1, 'name': 'Ali','age': 21,'address': 'Fergana'},
    {'id': 2, 'name': 'Eshmat', 'age': 12, 'address': 'Andijon'},
    {'id': 1, 'name': 'Tesha', 'age': 29, 'address': 'Xiva'},
    {'id': 1, 'name': 'Sobir', 'age': 39, 'address': 'Toshkent'},
    {'id': 1, 'name': 'Bekjon', 'age': 23, 'address': 'Namangan'}
]
@app.get("/users")
def get_users():
    return users



@app.get("/users/{user_id}")
def get_user_id(user_id: int):
    for user in users:
        if user["id"] ==user_id:
            return user
    return  {"message": "user topilmadi"}



@app.get("/users/address/{address}")
def get_address(address: str):
    result = []
    for user in users:
        if user["address"].lower() ==  address.lower():
            result.append(user)
    return result

if __name__ == '__main__':
    uvicorn.run(app,port=8002)