from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


from pwdlib import PasswordHash
import pymysql.cursors
from DBManagement import DBFunctions

from ..HomePage.home import openHomePage




def openLoginPage(app: FastAPI, connection: DBFunctions):


    #Creates the password hasher for the signup
    passwordHash = PasswordHash.recommended()

    #Creates the path to the home page
    openHomePage(app)





    #---------------------------------------------------------------------------------------------------------------------------------------------------------





    #Exposes/Shows the files under the directory
    app.mount("/staticLogin", StaticFiles(directory = "Scenes/LoginPage/Template"), name = "staticLogin")

    #Uses Jinja to find the html file in the directory
    loginTemplate = Jinja2Templates(directory = "Scenes/LoginPage/Template")





    #---------------------------------------------------------------------------------------------------------------------------------------------------------






    #Registers a get handler at / that returns an HTML response
    @app.get("/", response_class = HTMLResponse)


    #The view function that showcases the html page when a request to a website is made
    def loginPage(request: Request):
        return loginTemplate.TemplateResponse(request = request, name = "LoginPage.html")









    #---------------------------------------------------------------------------------------------------------------------------------------------------------







    #Creates a POST handler at /login for form submissions.
    @app.post("/login")




    #Extracts required email and password strings from form data
    def handle_login(email: str = Form(...), password: str = Form(...)):

        connection = DBFunctions.getConnection()
        cursor = connection.cursor(pymysql.cursors.DictCursor)
        
        try:
            cursor.execute(
                #Selects the password and email where the email matches the input field
                """
                select email, password from customer
                where email = %s
                """,
                (email,)
            )


            #Gets the user tuple
            user = cursor.fetchone()

            dbEmail = user["email"] if user else None
            dbPassword = user["password"] if user else None

            #Checks if the email is a match
            isMatch = bool(
                dbEmail is not None
                and dbPassword is not None
                and passwordHash.verify(password, dbPassword)
            )



            if not isMatch:
                raise HTTPException(status_code = 401, detail = "Invalid email or password")
            


            #Goes to the home page if the response was a success
            return RedirectResponse(url = "/home", status_code = 303)






        #Catches as other error if anything happens
        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code = 500, detail = str(err))


        #Closes the cursor
        finally:
            cursor.close()
            connection.close()









    #---------------------------------------------------------------------------------------------------------------------------------------------------------









    # Registers a POST handler at /signup for registration forms.
    @app.post("/signup")


    #Signup handler function
    def handle_signup(

        #Reads required name from the submitted form.
        customerName: str = Form(...),

        #Reads required email from the submitted form.
        email: str = Form(...),

        #Reads required password from the submitted form.
        password: str = Form(...),
        ):



        hashedPassword = passwordHash.hash(password)
        cursor = connection.cursor(pymysql.cursors.DictCursor)





        try:
            cursor.execute(
                """
                insert into customer (customerName, email, password)
                values (%s, %s, %s)
                """,
                (customerName, email, hashedPassword),
            )
            connection.commit()  # save the row


            #Goes to the home page if the response was a success
            return RedirectResponse(url = "/home", status_code = 303)








        #Raises an error catch if the user tries to add a user that already exists in the DB
        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code = 409, detail = f"User already exists: {str(err)}")


        #Catches as other error if anything happens
        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code = 500, detail = str(err))


        #Closes the cursor
        finally:
            cursor.close()
            connection.close()







    #---------------------------------------------------------------------------------------------------------------------------------------------------------
