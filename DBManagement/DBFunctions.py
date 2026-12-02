import os
import pymysql
import pymysql.cursors
from dotenv import load_dotenv



load_dotenv()

#function to get connection to the database
def getConnection():
    return pymysql.connect(
        host = "127.0.0.1",
        port = 3306,
        user = os.getenv("MYSQL_USER"),
        password = os.getenv("MYSQL_PASSWORD"),
        database = "ticket_booking_system",
        cursorclass = pymysql.cursors.DictCursor,
    )

