import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2B7GncnsxkbqyZV.root",
        password="GkSt90eDT8kyNIpo",
        database="student_task_manag"
    )

    return connection