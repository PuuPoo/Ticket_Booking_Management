from fastapi import Body, FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

from DBManagement import DBFunctions



def openConcessionPage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/concessions", StaticFiles(directory = "Scenes/ConcessionPage/Template"), name = "staticConcession")


    #Uses Jinja to find the html file in the directory
    concessionsTemplate = Jinja2Templates(directory ="Scenes/ConcessionPage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/concession", response_class = HTMLResponse)
    def getConcessionPage(request: Request):
        return concessionsTemplate.TemplateResponse(request = request, name = "ConcessionPage.html")


#---------------------------------------------------------------------------------------------------------------------------------------------------------
