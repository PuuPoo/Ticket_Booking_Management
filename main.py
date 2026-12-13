from fastapi import FastAPI
import uvicorn
from starlette.middleware.sessions import SessionMiddleware


from DBManagement import DBFunctions
from Scenes.LoginPage.login import openLoginPage
from Scenes.HomePage.home import openHomePage
from Scenes.TicketsPage.ticket import openTicketsPage
from Scenes.TheatrePage.theatre import openTheatresPage
from Scenes.MoviePage.movie import openMoviePage
from Scenes.SeatsPage.seat import openSeatsPage
from Scenes.ConcessionPage.concession import openConcessionPage
from Scenes.PaymentPage.payment import openPaymentPage
from Scenes.TicketConfirmationPage.ticketConfirmation import openTicketConfirmationPage
from Scenes.AdminPage.admin import openAdminPage







#Instantiate the fastAPI application/module
app = FastAPI()

connection = DBFunctions.getConnection()

app.add_middleware(SessionMiddleware, secret_key = "key")

#Creates the path to the Login page
openLoginPage(app, connection)


#Creates the path to the home page
openHomePage(app, connection)

#Creates the path to the Ticket page
openTicketsPage(app, connection)

#Creates the path to the Theatre page
openTheatresPage(app, connection)

#Creates the path to the Movie page
openMoviePage(app, connection)

#Creates the path to the Seats page
openSeatsPage(app, connection)


#Creates the path to the Concession page
openConcessionPage(app, connection)


#Creates the path to the Payment page
openPaymentPage(app, connection)


#Creates the path to the Ticket Confirmation Page
openTicketConfirmationPage(app, connection)

#Creates the path to the Admin Confirmation Page
openAdminPage(app, connection)





if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
