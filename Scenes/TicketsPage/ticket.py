from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from DBManagement import DBFunctions

def openTicketsPage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/tickets", StaticFiles(directory = "Scenes/TicketsPage/Template"), name = "staticTickets")



    #Uses Jinja to find the html file in the directory
    ticketsTemplate = Jinja2Templates(directory ="Scenes/TicketsPage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/tickets", response_class = HTMLResponse)
    def getTicketsPage(request: Request):
        return ticketsTemplate.TemplateResponse(request = request, name = "TicketPage.html")


