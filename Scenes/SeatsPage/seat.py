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
        return seatsTemplate.TemplateResponse(request = request, name = "SeatsPage.html")


#---------------------------------------------------------------------------------------------------------------------------------------------------------


    @app.get("/api/booked-seats")
    def bookedSeatsInformation(showtimeID: int):
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                delete from Showtime_Seat
                where showtimeID = %s
                    and status = 'HELD'
                    and holdExpires <= now()
                """,
                (showtimeID,),
            )

            connection.commit()


            cursor.execute(
                """
                select s.showtimeID, seat.seatCode, seat.status
                from showtime s
                    left join Showtime_Seat seat on s.showtimeID = seat.showtimeID
                where s.showtimeID = %s 
                """,
                (showtimeID,)
            )

            seats = cursor.fetchall()

            return[
                {
                    "showtimeID": seat["showtimeID"],
                    "seatCode": seat["seatCode"],
                    "status": seat["status"],
                }
                for seat in seats
            ]


        
        except Exception as e:
            print("bookedSeatsInformation error:", repr(e))
            raise HTTPException(status_code = 500, detail = str(e))


        finally:
            cursor.close()