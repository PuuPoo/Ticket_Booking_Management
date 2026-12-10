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

    @app.get("/concessions", response_class = HTMLResponse)
    def getConcessionPage(request: Request):
        return concessionsTemplate.TemplateResponse(request = request, name = "ConcessionPage.html")


#---------------------------------------------------------------------------------------------------------------------------------------------------------


    #Gets the concessions from the database
    @app.get("/api/concessions")
    def get_concessions():

        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                select concessionTypeID, concessionName, price, type
                from Concession_Type 
                """
            )

            concessions = cursor.fetchall()

            return[
                {
                    "concessionTypeID": concession["concessionTypeID"],
                    "concessionName": concession["concessionName"],
                    "price": concession["price"],
                    "type": concession["type"]
                }
                for concession in concessions
            ]


        
        except Exception as e:
            raise HTTPException(status_code = 500, detail = str(e))


        finally:
            cursor.close()