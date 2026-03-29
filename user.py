from db import get_conn

#取所有用户信息
def get_all_users():
    conn=get_conn()
    cursor=conn.cursor()
    cursor.execute('select * from user')
    users=cursor.fetchall()
    cursor.close()
    conn.close()
    return users

#按id取信息
def get_user_by_id(user_id):
    conn=get_conn()
    cursor=conn.cursor()
    cursor.execute('select * from user where id=%s',(user_id,))
    user=cursor.fetchone()
    cursor.close()
    conn.close()
    return user

