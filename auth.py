import sqlite3

DATABASE_NAME = "database/smartstudy.db"


def register_user(name, email, password, education):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO users(name,email,password,education)
    VALUES(?,?,?,?)
    """, (name, email, password, education))

    connection.commit()
    connection.close()


def login_user(email, password):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
    SELECT * FROM users
    WHERE email=? AND password=?
    """, (email, password))

    user = cursor.fetchone()

    connection.close()

    return user