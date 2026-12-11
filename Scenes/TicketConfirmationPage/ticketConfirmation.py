from fastapi import FastAPI, Request, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors
from collections import Counter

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


    @app.get("/api/Ticket-Confirmation-Booking")
    def getTicketBookingInformation(showtimeID: int, contactEmail: str, payment: str, totalAmount: int, foodIDs: list[int] = Query(default=[]), seats: list[str] = Query(...)):
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            #Gets the customer id
            cursor.execute(
                """
                select customerID 
                from customer
                where email = %s
                """,
                (contactEmail,)
            )
            customerInformation = cursor.fetchone()
            customerID = customerInformation["customerID"]

            #Deduplicated seats while preserving order so duplicate seat params do not double-book
            uniqueSeats = list(dict.fromkeys(seats))

            #This will commit the showtime seat information
            for seat in uniqueSeats:
                cursor.execute(
                    """
                    insert into Showtime_Seat (showtimeID, customerID, seatCode, status, holdExpires) 
                    values (%s, %s, %s, %s, current_timestamp)

                    """,
                    (showtimeID, customerID, seat, "BOOKED"),
                )
                connection.commit()  # save the row






            ticketIDs = []
            #Inserts the ticket information into the DB
            for seat in uniqueSeats:

                cursor.execute(
                    """
                    select showtimeSeatID 
                    from Showtime_Seat
                    where seatCode = %s and showtimeID = %s
                    """,
                    (seat, showtimeID)
                )

                showtimeSeatIDInformation = cursor.fetchone()
                showtimeSeatID = showtimeSeatIDInformation["showtimeSeatID"]

                
                cursor.execute(
                    """
                    insert into Ticket (customerID, showtimeID, showtimeSeatID) 
                    values (%s, %s, %s)

                    """,
                    (customerID, showtimeID, showtimeSeatID),
                )
                ticketIDs.append(cursor.lastrowid)
                connection.commit()  # save the row






            #Inserts the Concession Purchase Information into the DB
            if foodIDs and ticketIDs:
                primaryTicketID = ticketIDs[0]
                foodCounts = Counter(foodIDs)

                for foodID, qty in foodCounts.items():
                    cursor.execute(
                        """
                        insert into Concession_Purchase (ticketID, concessionTypeID, quantity)

                        values (%s, %s, %s)

                        """,
                        (primaryTicketID, foodID, qty),
                    )
                    connection.commit()  # save the row


            


            
            
            
            #Inserts the Payment Information into the DB
            if ticketIDs:
                baseShare, remainder = divmod(totalAmount, len(ticketIDs))


                for index, ticketID in enumerate(ticketIDs):
                    ticketPaymentPrice = baseShare + (remainder if index == 0 else 0)
                    cursor.execute(
                        """
                        insert into Payment (ticketID, price, paymentMethod, paymentStatus, paidAt, createdAt, updatedAt)
                        values (%s, %s, %s, %s, current_timestamp, current_timestamp, current_timestamp)
                        """,
                        (ticketID, ticketPaymentPrice, payment, "Completed"),
                    )
                connection.commit()



            return {
                "status": "ok",
                "customerID": customerID,
                "showtimeID": showtimeID,
                "seats": uniqueSeats,
                "ticketIDs": ticketIDs,
                "payment": payment,
            }






        #Raises an error catch if the commit breaks any rules
        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code = 409, detail = f"Commit is breaking a rule: {str(err)}")
        
        
        #Catches as other error if anything happens
        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code = 500, detail = str(err))


        finally:
            cursor.close()