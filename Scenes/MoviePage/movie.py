from fastapi import FastAPI, Request, HTTPException, Body
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

from DBManagement import DBFunctions


def openMoviePage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/movie", StaticFiles(directory = "Scenes/MoviePage/Template"), name = "staticMovie")

    app.mount("/static/movieBanners", StaticFiles(directory = "MovieAssets/Banners"), name = "staticMovieBanners")




    #Uses Jinja to find the html file in the directory
    movieTemplate = Jinja2Templates(directory ="Scenes/MoviePage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------



    @app.get("/movie", response_class = HTMLResponse)
    def getMoviePage(request: Request, title: str):
        request.session["title"] = title        
        return movieTemplate.TemplateResponse(request = request, name = "MoviePage.html")




#----------------------------------------------------------------------------------------------------------------------------------------------------



    @app.get("/api/movie-detail")
    def moviePage(title: str):
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                select title, genre, rating, showing, bannerPath, description
                from movie 
                where title = %s
                """,
                (title,)
            )

            movie = cursor.fetchone()

            return[
                {
                    "title": movie["title"],
                    "genre": movie["genre"],
                    "rating": movie["rating"],
                    "showing": movie["showing"],
                    "bannerPath": movie["bannerPath"],
                    "description": movie["description"],
                }
            ]


        
        except Exception as e:
            raise HTTPException(status_code = 500, detail = str(e))


        finally:
            cursor.close()


#----------------------------------------------------------------------------------------------------------------------------------------------------




    @app.get("/api/movie-showtime")
    def showtimeInformation(title: str):
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                select movieID
                from movie
                where title = %s
                """,
                (title,)
            )

            movie = cursor.fetchone()

            cursor.execute(
                """
                select s.showtimeID, t.address, sct.theatreScreenName, sct.priceMultiplier, s.startTime, s.endTime, m.basePrice, st.seatCapacity,

                
                count(
                    case
                        when ss.status = 'BOOKED' or (ss.status = 'HELD' and ss.holdExpires > now())
                        then ss.showtimeSeatID
                    end
                ) as takenSeats

                



                from showtime s
                    left join studio st on s.studioID = st.studioID
                    
                    left join theatre t on st.theatreID = t.theatreID

                    left join screen_type sct on st.screenTypeID = sct.screenTypeID

                    left join movie m on s.movieID = m.movieID

                    left join Showtime_Seat ss on ss.showtimeID = s.showtimeID


                    where m.movieID = %s
                    group by s.showtimeID, t.address, sct.theatreScreenName, sct.priceMultiplier, s.startTime, s.endTime, m.basePrice, st.seatCapacity
                """,
                (movie["movieID"],)
            )

            shows = cursor.fetchall()


            return[
                {
                    "showtimeID": show["showtimeID"],
                    "address": show["address"],
                    "screenName": show["theatreScreenName"],
                    "priceMultiplier": show["priceMultiplier"],
                    "startTime": show["startTime"],
                    "endTime": show["endTime"],
                    "basePrice": show["basePrice"],
                    "seatCapacity": int(show["seatCapacity"]),
                    "takenSeats": int(show["takenSeats"] or 0),
                    "availableSeats": max(0, int(show["seatCapacity"]) - int(show["takenSeats"] or 0),),
                }
                for show in shows
            ]


        
        except Exception as e:
            raise HTTPException(status_code = 500, detail = str(e))


        finally:
            cursor.close()  



#----------------------------------------------------------------------------------------------------------------------------------------------------


    #Posts the showtime information that will be used
    @app.post("/api/select-showtime")
    def selectShowtime(request: Request, payload: dict = Body(...)):
        request.session["selected_showtime"] = {
            "showtimeId": payload.get("showtimeId"),
            "address": payload.get("address"),
            "screen_type": payload.get("screenName"),
            "start_time": payload.get("startTime"),
            "end_time": payload.get("endTime"),
        }
        return {"status": "ok"}