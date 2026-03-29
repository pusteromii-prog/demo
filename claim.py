from db import get_conn

def get_claims_by_policy(policy_id):
    conn=get_conn()
    cursor=conn.cursor()
    cursor.execute('select * from claims where policy_id=%s',(policy_id,))
    claims=cursor.fetchall()
    cursor.close()
    conn.close()
    return claims