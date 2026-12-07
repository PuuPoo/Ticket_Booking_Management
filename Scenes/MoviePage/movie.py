from fastapi import FastAPI, Request, HTTPException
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
                select t.address, sct.theatreScreenName, sct.priceMultiplier, s.startTime, s.endTime, m.basePrice

                from showtime s
                    left join studio st on s.studioID = st.studioID
                    
                    left join theatre t on st.theatreID = t.theatreID

                    left join screen_type sct on st.screenTypeID = sct.screenTypeID

                    left join movie m on s.movieID = m.movieID


                    where m.movieID = %s
                    group by t.address, sct.theatreScreenName, sct.priceMultiplier, s.startTime, s.endTime, m.basePrice
                """,
                (movie["movieID"],)
            )

            shows = cursor.fetchall()


            return[
                {
                    "address": show["address"],
                    "screenName": show["theatreScreenName"],
                    "priceMultiplier": show["priceMultiplier"],
                    "startTime": show["startTime"],
                    "endTime": show["endTime"],
                    "basePrice": show["basePrice"],
                }
                for show in shows
            ]


        
        except Exception as e:
            raise HTTPException(status_code = 500, detail = str(e))


        finally:
            cursor.close()  