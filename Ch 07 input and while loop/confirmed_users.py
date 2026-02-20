# start with a list of users thast nee to be verfied
unconfirmed_users = ["amir", "parsa",
                     "malek", "gorbeh nareh", "manga froshian"]
confirmed_users = []

# Verify each user until there is no more unverified user
while unconfirmed_users:
    current_user = unconfirmed_users.pop(0)

    print(f"Verify user: {current_user.title()}")
    confirmed_users.append(current_user)

# Display verified users
for user in confirmed_users:
    print(user)
