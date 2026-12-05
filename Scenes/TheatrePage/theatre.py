from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates



def openTheatresPage(app: FastAPI):


    #Exposes/Shows the files under the directory
    app.mount("/static/theatres", StaticFiles(directory = "Scenes/TheatrePage/Template"), name = "staticTheatres")



    #Uses Jinja to find the html file in the directory
    theatresTemplate = Jinja2Templates(directory ="Scenes/TheatrePage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/theatres", response_class = HTMLResponse)
    def getTheatrePage(request: Request):
        return theatresTemplate.TemplateResponse(request = request, name = "TheatrePage.html")


