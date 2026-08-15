from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def main():
    return {
        "name":"Naeem",
        "email":"abc@gmail.com"
    }

@app.post('/users')
def PostData(name):
    return {"message":"thanks your name is recieved"}
    