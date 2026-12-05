from fastapi import FastAPI
import uvicorn

from DBManagement import DBFunctions
from Scenes.LoginPage.login import openLoginPage



#Instantiate the fastAPI application/module
app = FastAPI()

connection = DBFunctions.getConnection()

openLoginPage(app, connection)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

