from fastapi import FastAPI, Request, HTTPException, Body
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

from DBManagement import DBFunctions


def openTicketConfirmationPage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/TicketConfirmation", StaticFiles(directory = "Scenes/TicketConfirmationPage/Template"), name = "staticTicketConfirmation")



    #Uses Jinja to find the html file in the directory
    ticketConfirmationTemplate = Jinja2Templates(directory ="Scenes/TicketConfirmationPage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------



    @app.get("/TicketConfirmation", response_class = HTMLResponse)
    def getTicketConfirmationPage(request: Request):
        return ticketConfirmationTemplate.TemplateResponse(request = request, name = "TicketConfirmationPage.html")




#----------------------------------------------------------------------------------------------------------------------------------------------------


