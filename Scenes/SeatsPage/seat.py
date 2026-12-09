from fastapi import Body, FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

from DBManagement import DBFunctions



def openSeatsPage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/seats", StaticFiles(directory = "Scenes/SeatsPage/Template"), name = "staticSeat")


    #Uses Jinja to find the html file in the directory
    seatsTemplate = Jinja2Templates(directory ="Scenes/SeatsPage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------



    @app.get("/seats", response_class = HTMLResponse)
    def getSeatsPage(request: Request):
        
        return seatsTemplate.TemplateResponse(request = request, name = "SeatPage.html")




#----------------------------------------------------------------------------------------------------------------------------------------------------



