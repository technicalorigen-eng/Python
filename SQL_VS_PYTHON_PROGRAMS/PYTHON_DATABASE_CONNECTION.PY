
try:
    import oracledb
except ImportError as error:
    print("Unable to load python-oracledb:", error)
    print(
        "Windows Application Control is blocking a required python-oracledb "
        "native DLL. Allow the package DLL or run Python from an approved "
        "location, then try again."
    )
    raise SystemExit(1)

# ==================================================
# DATABASE CONNECTIVITY USING PYTHON
# ORACLE | SQL SERVER | MYSQL
# ==================================================


# --------------------------------------------------
# 1. ORACLE DATABASE CONNECTION (EXECUTABLE)
# --------------------------------------------------

connection = None
cursor = None

try:
    # Database configuration
    connection = oracledb.connect(
        user="datauser",
        password="datauser",
        dsn="localhost:1521/XEPDB1"
    )

    print("Oracle Database Connected Successfully!")

    # Create cursor
    cursor = connection.cursor()

    # Execute SQL query
    query = """
        SELECT
            order_id,
            customer_id,
            order_amount,
            order_status
        FROM orders
        ORDER BY order_id
    """

    cursor.execute(query)

    # Fetch records
    rows = cursor.fetchmany(5)

    print("\nOrder Details:")

    for row in rows:
        print(row)

except oracledb.Error as error:
    print("Oracle Database Error:", error)

finally:
    # Close cursor
    if cursor is not None:
        cursor.close()
        print("\nCursor Closed!")

    # Close connection
    if connection is not None:
        connection.close()
        print("Oracle Connection Closed!")


# --------------------------------------------------
# 2. SQL SERVER DATABASE CONNECTION
# --------------------------------------------------

# import pyodbc
#
# connection = pyodbc.connect(
#     "DRIVER={ODBC Driver 18 for SQL Server};"
#     "SERVER=localhost;"
#     "DATABASE=YourDatabase;"
#     "UID=your_username;"
#     "PWD=your_password;"
#     "Encrypt=yes;"
#     "TrustServerCertificate=yes;"
# )
#
# cursor = connection.cursor()
#
# cursor.execute("SELECT GETDATE()")
#
# print(cursor.fetchone())
#
# cursor.close()
# connection.close()


# --------------------------------------------------
# 3. MYSQL DATABASE CONNECTION
# --------------------------------------------------

# import mysql.connector
#
# connection = mysql.connector.connect(
#     host="localhost",
#     port=3306,
#     user="your_username",
#     password="your_password",
#     database="your_database"
# )
#
# cursor = connection.cursor()
#
# cursor.execute("SELECT NOW()")
#
# print(cursor.fetchone())
#
# cursor.close()
# connection.close()
