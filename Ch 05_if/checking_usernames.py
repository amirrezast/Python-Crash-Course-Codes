usernames = ['sara', 'justin', 'amir', 'Gyro', 'cinderella']
usernames_copy = [name.lower() for name in usernames]
print(usernames_copy)
new_usernames = ['Cinderella', 'GYRO', 'coco', 'pew', 'sandman']
for name in new_usernames:
    if name.lower() in usernames_copy:
        print(f'sorry {name} already taken, Please choose an other username')
    else:
        print(f'{name},Thanks for signup')
