from user import get_all_users
from user import get_user_by_id
from policy import get_policies_by_user
from claim import get_claims_by_policy

users = get_all_users()
print("所有用户：")
for u in users:
    print(u)

user_id = users[0][0]

policies = get_policies_by_user(user_id)
print("\n该用户的保单：")
for p in policies:
    print(p)

policy_id = policies[0][0]

claims = get_claims_by_policy(policy_id)
print("\n该保单的理赔：")
for c in claims:
    print(c)

