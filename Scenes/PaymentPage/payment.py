from fastapi import Body, FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

from DBManagement import DBFunctions



def openPaymentPage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/payment", StaticFiles(directory = "Scenes/PaymentPage/Template"), name = "staticPayment")


    #Uses Jinja to find the html file in the directory
    paymentsTemplate = Jinja2Templates(directory ="Scenes/PaymentPage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/payment", response_class = HTMLResponse)
    def getPaymentPage(request: Request):
        return paymentsTemplate.TemplateResponse(request = request, name = "PaymentPage.html")


#---------------------------------------------------------------------------------------------------------------------------------------------------------


