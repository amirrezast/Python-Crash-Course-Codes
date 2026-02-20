banned_users = ['ali', 'shir', 'hamid']
users = ['amin', 'shir']

for user in users:
    if user not in banned_users:
        print(f'Welcome {user.title()}')
    else:
        print(f'FUCK OFF {user.title()}')
