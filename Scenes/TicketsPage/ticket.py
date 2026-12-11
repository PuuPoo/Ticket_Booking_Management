from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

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

    

#---------------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/api/Show-Tickets")
    def getTicketBookingInformation(contactEmail: str):
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            #Gets the customer id
            cursor.execute(
                """
                select customerID 
                from customer
                where email = %s
                """,
                (contactEmail,),
            )
            customerInformation = cursor.fetchone()
            customerID = customerInformation["customerID"]


            #Get all the tickets related to the customer
            cursor.execute(
                """
                select ticketID
                from Ticket
                where customerID = %s

                """,
                (customerID,),
            )

            ticketRows = cursor.fetchall()

            #Checks if the customer has a ticker ot not
            ticketIDs = [ticket["ticketID"] for ticket in ticketRows]



            if not ticketIDs:
                return {
                    "status": "ok",
                    "customerID": customerID,
                    "showtimeID": None,
                    "ticketIDs": [],
                    "payment": 0,
                    "bookings": [],
                    "booking": None,
                }

        
            ticketInformations = []
            for ticketID in ticketIDs:
                #Joins all the needed tables for the information on ticketID
                cursor.execute(
                    """
                    select ticket.customerID, ticket.showtimeID, movie.title, theatre.address, showT.startTime, showT.endTime, seats.seatCode, payment.price, cp.quantity, ct.concessionName
                    from Ticket ticket
                        left join Showtime showT on showT.showtimeID = ticket.showtimeID

                        left join Showtime_Seat seats on seats.showtimeSeatID = ticket.showtimeSeatID
    
                        left join Payment payment on payment.ticketID = ticket.ticketID

                        left join Concession_Purchase cp on cp.ticketID = ticket.ticketID

                        left join Concession_Type ct on ct.concessionTypeID = cp.concessionTypeID
    
                        left join Movie movie on movie.movieID = showT.movieID

                        left join Studio studio on studio.studioID = showT.studioID

                        left join Theatre theatre on theatre.theatreID = studio.theatreID


                        where ticket.ticketID = %s
                    """,
                    (ticketID,), 
                )


                ticketInformation = cursor.fetchall()
                ticketInformations.extend(ticketInformation)



            # Group all the collected rows by (customerID, showtimeID)

            bookingInformation = {}



            for ticketInformation in ticketInformations:
                #Creates a two-value tuple identifying a unique customer-and-showtime pair
                #This is because of the way the DB is designed that 2 seatcodes = 2 entries of showtime_seat
                #So instead of having 2 blocks of ticket in the ticket page we can combine them 

                groupingKey = (ticketInformation["customerID"], ticketInformation["showtimeID"])



                #Checks if the grouping key is in the saved variable (if so skip it)
                if groupingKey not in bookingInformation:
                    startTime = ticketInformation["startTime"]
                    endTime = ticketInformation["endTime"]
                    bookingInformation[groupingKey] = {
                        "movieName": ticketInformation["title"],
                        "showtimeID": ticketInformation["showtimeID"],
                        "date": startTime.strftime("%Y-%m-%d"),
                        "time": (f"{startTime.strftime('%H:%M')} - {endTime.strftime('%H:%M')}"),
                        "seats": [],
                        "concessions": [],  
                        "totalPaid": 0,
                        "address": ticketInformation["address"],
                    }


                #Fills in the seat code for those having more than 1 seat per showtime for the same movie
                bookingGroup = bookingInformation[groupingKey]
                if ticketInformation["seatCode"] not in bookingGroup["seats"]:
                    bookingGroup["seats"].append(ticketInformation["seatCode"])

                concessionName = ticketInformation.get("concessionName")
                quantity = ticketInformation.get("quantity")
                if concessionName and quantity:
                    concessionLabel = f"{concessionName} ×{quantity}"
                    if concessionLabel not in bookingGroup["concessions"]:
                        bookingGroup["concessions"].append(concessionLabel)

                bookingGroup["totalPaid"] += ticketInformation["price"]


            #Drop the key and get only the values of the bookingInformation into a dict
            bookedTickets = list(bookingInformation.values())



            return {
                "status": "ok",
                "customerID": customerID,
                "showtimeID": bookedTickets[0]["showtimeID"],
                "ticketIDs": ticketIDs,
                "payment": sum(payments["totalPaid"] for payments in bookedTickets),
                "bookings": bookedTickets,
                "booking": bookedTickets[0]
            }


        
        #Catches as other error if anything happens
        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code = 500, detail = str(err))


        finally:
            cursor.close()