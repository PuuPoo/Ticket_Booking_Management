from datetime import timedelta
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors


from DBManagement import DBFunctions



def openTheatresPage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/theatres", StaticFiles(directory = "Scenes/TheatrePage/Template"), name = "staticTheatres")



    #Uses Jinja to find the html file in the directory
    theatresTemplate = Jinja2Templates(directory ="Scenes/TheatrePage/Template" )






    def formatTime(time):
        total_seconds = int(time.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        return f"{hours:02d}:{minutes:02d}"


#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/theatres", response_class = HTMLResponse)
    def getTheatrePage(request: Request):
        return theatresTemplate.TemplateResponse(request = request, name = "TheatrePage.html")





    @app.get("/api/theatres")
    def get_theatres():

        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                select t.theatreName, t.address, t.openTime, t.closeTime, count(s.studioID) as totalStudio
                from theatre t 
                left join studio s on t.theatreID = s.theatreID
                group by t.theatreID, t.theatreName, t.address, t.openTime, t.closeTime
                """
            )

            theatres = cursor.fetchall()

            return[
                {
                    "theatreName": theatre["theatreName"],
                    "address": theatre["address"],
                    "openTime": formatTime(theatre["openTime"]),
                    "closeTime": formatTime(theatre["closeTime"]),
                    "totalStudio":theatre["totalStudio"]
                }
                for theatre in theatres
            ]


        
        except Exception as e:
            raise HTTPException(status_code = 500, detail = str(e))


