from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import time, datetime


import pymysql.cursors
from DBManagement import DBFunctions





def openAdminPage(app: FastAPI, connection: DBFunctions):



#---------------------------------------------------------------------------------------------------------------------------------------------------------





    #Exposes/Shows the files under the directory
    app.mount("/staticAdmin", StaticFiles(directory = "Scenes/AdminPage/Template"), name = "staticAdmin")

    #Uses Jinja to find the html file in the directory
    adminTemplate = Jinja2Templates(directory = "Scenes/AdminPage/Template")





#---------------------------------------------------------------------------------------------------------------------------------------------------------






    #Registers a get handler at / that returns an HTML response
    @app.get("/admin", response_class = HTMLResponse)


    #The view function that showcases the html page when a request to a website is made
    def loginPage(request: Request):
        return adminTemplate.TemplateResponse(request = request, name = "AdminPage.html")









#---------------------------------------------------------------------------------------------------------------------------------------------------------





    @app.post("/api/admin/insert/screen-type")
    #Screen_Type handler function for insertion
    def handleScreenTypeInsertion(
        request: Request,

        #Reads required name from the submitted form.
        theatreScreenName: str = Form(...),

        #Reads required price multiplier from the submitted form.
        priceMultiplier: float = Form(...),
        ):

        cleanedName = theatreScreenName.strip()



        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                insert into Screen_Type (theatreScreenName, priceMultiplier)
                values (%s, %s)
                """,
                (cleanedName, priceMultiplier),
            )
            connection.commit()  # save the row

            return {
                "status": "ok",
                "theatreScreenName": cleanedName,
                "priceMultiplier": priceMultiplier,
            }




        #Raises an error catch if the admin tries to add a screen_type that already exists in the DB
        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code = 409, detail = f"Screen_Type already exists: {str(err)}")


        #Catches as other error if anything happens
        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code = 500, detail = str(err))


        #Closes the cursor
        finally:
            cursor.close()




#---------------------------------------------------------------------------------------------------------------------------------------------------------





    @app.post("/api/admin/insert/theatre")
    #Screen_Type handler function for insertion
    def handleScreenTypeInsertion(
        request: Request,

        #Reads required name from the submitted form.
        theatreName: str = Form(...),

        #Reads required address from the submitted form.
        address: str = Form(...),

        #Reads required openTime from the submitted form.
        openTime: time = Form(...),

        #Reads required closeTime from the submitted form.
        closeTime: time = Form(...),
        ):



        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                insert into Theatre (theatreName, address, openTime, closeTime)
                values (%s, %s, %s, %s)
                """,
                (theatreName, address, openTime, closeTime),
            )
            connection.commit()  # save the row

            return {
                "status": "ok",
                "theatreName": theatreName,
                "address": address,
                "openTime": openTime,
                "closeTime": closeTime,
            }




        #Raises an error catch if the admin tries to add a Theatre that already exists in the DB
        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code = 409, detail = f"Theatre already exists: {str(err)}")


        #Catches as other error if anything happens
        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code = 500, detail = str(err))


        #Closes the cursor
        finally:
            cursor.close()




#---------------------------------------------------------------------------------------------------------------------------------------------------------






    @app.post("/api/admin/insert/studio")
    def handleStudioInsertion(
        request: Request,
        theatreID: int = Form(...),
        screenTypeID: int = Form(...),
        seatCapacity: int = Form(...),
    ):
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                insert into Studio (theatreID, screenTypeID, seatCapacity)
                values (%s, %s, %s)
                """,
                (theatreID, screenTypeID, seatCapacity),
            )
            connection.commit()

            return {
                "status": "ok",
                "theatreID": theatreID,
                "screenTypeID": screenTypeID,
                "seatCapacity": seatCapacity,
            }

        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code=409, detail=f"Studio constraint failed: {str(err)}")

        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code=500, detail=str(err))

        finally:
            cursor.close()




    # ---------------------------------------------------------------------------------------------------------------------------------------------------------




    @app.post("/api/admin/insert/movie")
    def handleMovieInsertion(
        request: Request,
        title: str = Form(...),
        genre: str = Form(...),
        duration: time = Form(...),
        rating: str = Form(...),
        basePrice: float = Form(...),
        showing: bool = Form(False),
        description: str = Form(...),
        posterPath: str = Form(...),
        bannerPath: str | None = Form(None),
    ):
        cleanedBanner = bannerPath.strip() if bannerPath and bannerPath.strip() else None
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                insert into Movie (
                    title, genre, duration, rating, basePrice, showing, description, posterPath, bannerPath
                )
                values (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    title,
                    genre,
                    duration,
                    rating,
                    basePrice,
                    int(showing),
                    description,
                    posterPath,
                    cleanedBanner,
                ),
            )
            connection.commit()

            return {
                "status": "ok",
                "title": title,
                "genre": genre,
                "duration": duration,
                "rating": rating,
                "basePrice": basePrice,
                "showing": showing,
                "description": description,
                "posterPath": posterPath,
                "bannerPath": cleanedBanner,
            }

        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code=409, detail=f"Movie constraint failed: {str(err)}")

        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code=500, detail=str(err))

        finally:
            cursor.close()





    # ---------------------------------------------------------------------------------------------------------------------------------------------------------





    @app.post("/api/admin/insert/showtime")
    def handleShowtimeInsertion(
        request: Request,
        movieID: int = Form(...),
        studioID: int = Form(...),
        startTime: datetime = Form(...),
        endTime: datetime = Form(...),
    ):
        if endTime <= startTime:
            raise HTTPException(status_code=400, detail="endTime must be after startTime")
        
        cursor = connection.cursor(pymysql.cursors.DictCursor)


        try:
            cursor.execute(
                """
                select showtimeID, startTime, endTime
                from Showtime
                where studioID = %s and startTime < %s and endTime > %s
                """,
                (studioID, endTime, startTime),
            )
            conflict = cursor.fetchone()
            if conflict:
                raise HTTPException(status_code=409, detail=(f"Studio {studioID} already has showtime #{conflict['showtimeID']} "f"from {conflict['startTime']} to {conflict['endTime']}"),
            )

        
            cursor.execute(
                """
                insert into Showtime (movieID, studioID, startTime, endTime)
                values (%s, %s, %s, %s)
                """,
                (movieID, studioID, startTime, endTime),
            )
            connection.commit()

            return {
                "status": "ok",
                "movieID": movieID,
                "studioID": studioID,
                "startTime": startTime,
                "endTime": endTime,
            }

        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code=409, detail=f"Showtime constraint failed: {str(err)}")

        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code=500, detail=str(err))

        finally:
            cursor.close()





    # ---------------------------------------------------------------------------------------------------------------------------------------------------------




    @app.post("/api/admin/insert/showtime-seat")
    def handleShowtimeSeatInsertion(
        request: Request,
        showtimeID: int = Form(...),
        customerID: int = Form(...),
        seatCode: str = Form(...),
        status: str = Form(...),
        holdExpires: datetime = Form(...),
    ):
        cleanedSeat = seatCode.strip()
        cleanedStatus = status.strip()
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                insert into Showtime_Seat (showtimeID, customerID, seatCode, status, holdExpires)
                values (%s, %s, %s, %s, %s)
                """,
                (showtimeID, customerID, cleanedSeat, cleanedStatus, holdExpires),
            )
            connection.commit()

            return {
                "status": "ok",
                "showtimeID": showtimeID,
                "customerID": customerID,
                "seatCode": cleanedSeat,
                "seatStatus": cleanedStatus,
                "holdExpires": holdExpires,
            }

        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code=409, detail=f"Showtime_Seat already exists or invalid FK: {str(err)}")

        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code=500, detail=str(err))

        finally:
            cursor.close()





    # ---------------------------------------------------------------------------------------------------------------------------------------------------------





    @app.post("/api/admin/insert/concession-type")
    def handleConcessionTypeInsertion(
        request: Request,
        concessionName: str = Form(...),
        price: float = Form(...),
        type: str = Form(...),
    ):
        cleanedName = concessionName.strip()
        cleanedType = type.strip()
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            cursor.execute(
                """
                insert into Concession_Type (concessionName, price, type)
                values (%s, %s, %s)
                """,
                (cleanedName, price, cleanedType),
            )
            connection.commit()

            return {
                "status": "ok",
                "concessionName": cleanedName,
                "price": price,
                "type": cleanedType,
            }

        except pymysql.IntegrityError as err:
            connection.rollback()
            raise HTTPException(status_code=409, detail=f"Concession_Type already exists: {str(err)}")

        except pymysql.Error as err:
            connection.rollback()
            raise HTTPException(status_code=500, detail=str(err))

        finally:
            cursor.close()



# ---------------------------------------------------------------------------------------------------------------------------------------------------------





    @app.get("/api/admin/report/profit")
    def getProfitReport(
        theatreID: int | None = None,
        movieID: int | None = None,
    ):
        if theatreID is None and movieID is None:
            raise HTTPException(
                status_code = 400,
                detail="Provide at least one filter: theatreID, movieID, or both.",
            )

        cursor = connection.cursor(pymysql.cursors.DictCursor)

        try:
            where_clauses = ["1=1"]
            params: list = []

            if theatreID is not None:
                where_clauses.append("th.theatreID = %s")
                params.append(theatreID)

            if movieID is not None:
                where_clauses.append("m.movieID = %s")
                params.append(movieID)

            where_sql = " AND ".join(where_clauses)



            cursor.execute(
                f"""
                select
                    count(distinct t.ticketID) as ticketCount,
                    coalesce(sum(pay.paymentTotal), 0) as paymentTotal
                from Ticket t
                join Showtime_Seat ss on t.showtimeSeatID = ss.showtimeSeatID
                join Showtime st on ss.showtimeID = st.showtimeID
                join Movie m on st.movieID = m.movieID
                join Studio s on st.studioID = s.studioID
                join Theatre th on s.theatreID = th.theatreID
                join (
                    select ticketID, sum(price) as paymentTotal
                    from Payment
                    where paymentStatus = 'Completed'
                    group by ticketID
                ) pay on pay.ticketID = t.ticketID
                where {where_sql}
                """,
                params,
            )
            ticket_summary = cursor.fetchone() or {"ticketCount": 0, "paymentTotal": 0}




            # Concession totals linked to tickets that have at least one completed payment
            cursor.execute(
                f"""
                select
                coalesce(sum(cp.quantity * ct.price), 0) as concessionTotal
                from Concession_Purchase cp
                join Concession_Type ct on cp.concessionTypeID = ct.concessionTypeID
                join Ticket t on cp.ticketID = t.ticketID
                join Showtime_Seat ss on t.showtimeSeatID = ss.showtimeSeatID
                join Showtime st on ss.showtimeID = st.showtimeID
                join Movie m on st.movieID = m.movieID
                join Studio s on st.studioID = s.studioID
                join Theatre th on s.theatreID = th.theatreID
                where {where_sql}
                    and exists (
                        select 1
                        from Payment p
                        where p.ticketID = t.ticketID
                        and p.paymentStatus = 'Completed'
                )
                """,
                params,
            )
            concession_summary = cursor.fetchone() or {"concessionTotal": 0}

            payment_total = float(ticket_summary["paymentTotal"] or 0)
            concession_total = float(concession_summary["concessionTotal"] or 0)





            return {
                "status": "ok",
                "filters": {"theatreID": theatreID, "movieID": movieID},
                "ticketCount": int(ticket_summary["ticketCount"] or 0),
                "paymentTotal": round(payment_total, 2),
                "concessionTotal": round(concession_total, 2),
                "totalProfit": round(payment_total + concession_total, 2),
            }

        except pymysql.Error as err:
            raise HTTPException(status_code=500, detail=str(err))

        finally:
            cursor.close()