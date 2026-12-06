from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pymysql.cursors

from DBManagement import DBFunctions



def openHomePage(app: FastAPI, connection: DBFunctions):


    #Exposes/Shows the files under the directory
    app.mount("/static/home", StaticFiles(directory = "Scenes/HomePage/Template"), name = "staticHome")

    app.mount("/static/moviePosters", StaticFiles(directory = "MovieAssets/Posters"), name = "staticMoviePosters")

    app.mount("/static/movieBanners", StaticFiles(directory = "MovieAssets/Banners"), name = "staticMovieBanners")




    #Uses Jinja to find the html file in the directory
    homeTemplate = Jinja2Templates(directory ="Scenes/HomePage/Template" )


#---------------------------------------------------------------------------------------------------------------------------------------------------------



    @app.get("/home", response_class = HTMLResponse)
    def getHomePage(request: Request):
        return homeTemplate.TemplateResponse(request = request, name = "HomePage.html")




#----------------------------------------------------------------------------------------------------------------------------------------------------

    @app.get("/api/movies")
    def get_theatres():

        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                select title, genre, rating, showing, posterPath, bannerPath
                from movie 
                """
            )

            movies = cursor.fetchall()

            return[
                {
                    "title": movie["title"],
                    "genre": movie["genre"],
                    "rating": movie["rating"],
                    "showing": movie["showing"],
                    "posterPath": movie["posterPath"],
                    "bannerPath": movie["bannerPath"]
                }
                for movie in movies
            ]


        
        except Exception as e:
            raise HTTPException(status_code = 500, detail = str(e))


        finally:
            cursor.close()


