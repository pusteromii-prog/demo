from db import get_conn

def get_policies_by_user(user_id):
    conn=get_conn()
    cursor=conn.cursor()
    cursor.execute('select * from policies where user_id = %s',(user_id,))
    policies=cursor.fetchall()
    cursor.close()
    conn.close()
    return policies

