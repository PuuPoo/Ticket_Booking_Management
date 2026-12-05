from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from DBManagement import DBFunctions



def openHomePage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/home", StaticFiles(directory = "Scenes/HomePage/Template"), name = "staticHome")



    #Uses Jinja to find the html file in the directory
    homeTemplate = Jinja2Templates(directory ="Scenes/HomePage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/home", response_class = HTMLResponse)
    def getHomePage(request: Request):
        return homeTemplate.TemplateResponse(request = request, name = "HomePage.html")


