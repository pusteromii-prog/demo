import pymysql

def get_conn():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='9595',
        database='healthinsurance',
        charset='utf8mb4'
    )
