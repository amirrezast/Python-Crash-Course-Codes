friends_first_name = ['Hojat', 'Ali', 'Malek', 'Alireza', 'Shahab']
friends_last_name = ['Zakeri', 'Fathi', 'Azizi', 'Nikzad', 'Jafari']
friends_full_name = []
for friend in friends_first_name:
    full_name = f'{friend},{friends_last_name[friends_first_name.index(friend)]}'
    friends_full_name.append(full_name)
    print("\t" + friends_full_name[(friends_first_name.index(friend))])
    print(f'FUCK YOU {full_name}')
print(f"\n\n\tI would like to Fuck {friends_full_name[4].title()}".upper())
