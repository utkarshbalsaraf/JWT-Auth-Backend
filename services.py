import os
from time import time
import pyodbc
from dotenv import load_dotenv
from utils.password_utils import hash_password

load_dotenv()

conn_str =os.getenv("DB_CONNECTION")
def insert_user(fullname: str, username: str, password: str):
    """
    Insert a new user into SQL Server using the stored procedure InsertUserInformation.
    Password will be hashed before inserting.
    """
    max_retries = 3
    attempt = 0

    try:
        while attempt < max_retries:
            db_connection = None
            try:
                db_connection = pyodbc.connect(conn_str)
                db_cursor = db_connection.cursor()

                hashed_password = hash_password(password)
                insert_query = """
                    INSERT INTO UserInfo (FullName, UserName, Password)
                    VALUES (?, ?, ?)
                    """
                values = (fullname, username, hashed_password)

                    # call stored procedure
                db_cursor.execute(insert_query, values)

                db_connection.commit()
                break

            except pyodbc.Error as pe:
                if pe.args and pe.args[0] == "08S01":
                    attempt += 1
                    time.sleep(1)
                    continue
                raise
            finally:
                if db_connection:
                    try:
                        db_connection.close()
                    except:
                        pass
    except Exception as ex:
        raise ex


def get_token(Id: str) -> dict | None:
    """
    Check if a username exists in SQL Server using the stored procedure CheckUsernameExists.
    Returns True if the username exists, False otherwise.
    Retries up to 3 times if there is a transient connection error (08S01).
    """
    max_retries = 3
    attempt = 0

    while attempt < max_retries:
        db_connection = None
        try:
            db_connection = pyodbc.connect(conn_str)
            db_cursor = db_connection.cursor()

            # Call stored procedure
            get_query = """
                SELECT Id, RefreshToken FROM UserRefreshToken WHERE Id = ?
                """
            values = (Id)            
            db_cursor.execute(get_query, values)
            row = db_cursor.fetchone()

            if row:
                return {
                    "Id":row.Id,
                    "RefreshToken": row.RefreshToken,
                }
            else:
                return None

        except pyodbc.Error as pe:
            if pe.args and pe.args[0] == "08S01":  # Communication link failure
                attempt += 1
                time.sleep(1)
                continue
            raise
        finally:
            if db_connection:
                try:
                    db_connection.close()
                except Exception:
                    pass

    # If all retries failed, raise error
    raise ConnectionError("Failed to Get Token after multiple retries.")

def insert_token_info(Id:int,RefreshToken:str):
    """
    Insert a new user into SQL Server using the stored procedure InsertUserInformation.
    Password will be hashed before inserting.
    """
    max_retries = 3
    attempt = 0
    token_info = get_token(Id=Id)
    if token_info is None:
        try:
            while attempt < max_retries:
                db_connection = None
                try:
                    db_connection = pyodbc.connect(conn_str)
                    db_cursor = db_connection.cursor()

                    insert_query = """
                        INSERT INTO UserRefreshToken (Id , RefreshToken)
                        VALUES (?, ?)
                        """
                    values = (Id, RefreshToken)

                        # call stored procedure
                    db_cursor.execute(insert_query, values)

                    db_connection.commit()
                    break

                except pyodbc.Error as pe:
                    if pe.args and pe.args[0] == "08S01":
                        attempt += 1
                        time.sleep(1)
                        continue
                    raise
                finally:
                    if db_connection:
                        try:
                            db_connection.close()
                        except:
                            pass
        except Exception as ex:
            raise ex
    else:
        update_token_info(Id=Id,RefreshToken=RefreshToken)
    
def update_token_info(Id: int, RefreshToken: str):
    """
    Update the refresh token for a given user Id in SQL Server.
    """
    max_retries = 3
    attempt = 0

    try:
        while attempt < max_retries:
            db_connection = None
            try:
                db_connection = pyodbc.connect(conn_str)
                db_cursor = db_connection.cursor()

                update_query = """
                    UPDATE UserRefreshToken
                    SET RefreshToken = ?
                    WHERE Id = ?
                    """
                values = (RefreshToken, Id)
                db_cursor.execute(update_query, values)
                db_connection.commit()
                break

            except pyodbc.Error as pe:
                if pe.args and pe.args[0] == "08S01":
                    attempt += 1
                    time.sleep(1)
                    continue
                raise
            finally:
                if db_connection:
                    try:
                        db_connection.close()
                    except:
                        pass
    except Exception as ex:
        raise ex

def check_refresh_token_exists(Id: int) -> dict | None:
    """
    Check if a refresh token exists in SQL Server.
    Returns a dictionary with the token's Id if it exists, None otherwise.
    Retries up to 3 times if there is a transient connection error (08S01).
    """
    max_retries = 3
    attempt = 0

    while attempt < max_retries:
        db_connection = None
        try:
            db_connection = pyodbc.connect(conn_str)
            db_cursor = db_connection.cursor()

            # Call stored procedure
            get_query = """
                SELECT Id, RefreshToken FROM UserRefreshToken WHERE Id = ?
                """
            values = (Id,)
            db_cursor.execute(get_query, values)
            row = db_cursor.fetchone()

            if row:
                return {
                    "Id":row.Id,
                    "RefreshToken":row.RefreshToken
                }
            else:
                return None

        except pyodbc.Error as pe:
            if pe.args and pe.args[0] == "08S01":  # Communication link failure
                attempt += 1
                time.sleep(1)
                continue
            raise
        finally:
            if db_connection:
                try:
                    db_connection.close()
                except Exception:
                    pass

    # If all retries failed, raise error
    raise ConnectionError("Failed to check username existence after multiple retries.")

def check_username_exists(username: str) -> bool:
    """
    Check if a username exists in SQL Server using the stored procedure CheckUsernameExists.
    Returns True if the username exists, False otherwise.
    Retries up to 3 times if there is a transient connection error (08S01).
    """
    max_retries = 3
    attempt = 0

    while attempt < max_retries:
        db_connection = None
        try:
            db_connection = pyodbc.connect(conn_str)
            db_cursor = db_connection.cursor()

            # Call stored procedure
            db_cursor.execute("{CALL CheckUsernameExists (?)}", (username,))
            row = db_cursor.fetchone()

            if row and row[0] == 1:  # Expecting the proc to return 1 if exists
                return True
            return False

        except pyodbc.Error as pe:
            if pe.args and pe.args[0] == "08S01":  # Communication link failure
                attempt += 1
                time.sleep(1)
                continue
            raise
        finally:
            if db_connection:
                try:
                    db_connection.close()
                except Exception:
                    pass

    # If all retries failed, raise error
    raise ConnectionError("Failed to check username existence after multiple retries.")

def get_user_information_for_login(username: str) -> dict | None:
    """
    Retrieve user information from SQL Server for a given username.
    Returns a dictionary with keys: fullname, username, password if the user exists.
    Returns None if the username does not exist.
    Retries up to 3 times if there is a transient connection error (08S01).
    """
    max_retries = 3
    attempt = 0

    while attempt < max_retries:
        db_connection = None
        try:
            db_connection = pyodbc.connect(conn_str)
            db_cursor = db_connection.cursor()

            # Call stored procedure
            get_query = """
                SELECT Id, FullName, UserName, Password FROM UserInfo WHERE UserName = ?
                """
            values = (username)
            db_cursor.execute(get_query, values)
            row = db_cursor.fetchone()

            if row:
                return {
                    "id":row.Id,
                    "fullname": row.FullName,
                    "username": row.UserName,
                    "password": row.Password
                }
            else:
                return None

        except pyodbc.Error as pe:
            if pe.args and pe.args[0] == "08S01":  # Communication link failure
                attempt += 1
                time.sleep(1)
                continue
            raise
        finally:
            if db_connection:
                try:
                    db_connection.close()
                except Exception:
                    pass

    # If all retries failed, raise error
    raise ConnectionError("Failed to check username existence after multiple retries.")

def get_user_information_by_id(user_id: int) -> dict | None:
    """
    Retrieve user information from SQL Server for a given user ID.
    Returns a dictionary with keys: fullname, username, password if the user exists.
    Returns None if the user does not exist.
    Retries up to 3 times if there is a transient connection error (08S01).
    """
    max_retries = 3
    attempt = 0

    while attempt < max_retries:
        db_connection = None
        try:
            db_connection = pyodbc.connect(conn_str)
            db_cursor = db_connection.cursor()

            # Call stored procedure
            get_query = """
                SELECT Id, FullName, UserName, Password FROM UserInfo WHERE Id = ?
                """
            values = (user_id)
            db_cursor.execute(get_query, values)
            row = db_cursor.fetchone()

            if row:
                return {
                    "id":row.Id,
                    "fullname": row.FullName,
                    "username": row.UserName,
                }
            else:
                return None

        except pyodbc.Error as pe:
            if pe.args and pe.args[0] == "08S01":  # Communication link failure
                attempt += 1
                time.sleep(1)
                continue
            raise
        finally:
            if db_connection:
                try:
                    db_connection.close()
                except Exception:
                    pass

    # If all retries failed, raise error
    raise ConnectionError("Failed to check username existence after multiple retries.")