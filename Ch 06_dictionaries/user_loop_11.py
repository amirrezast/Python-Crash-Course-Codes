from multiprocessing.sharedctypes import Value


user_0 = {
    "username": "amirrezast",
    "name": "amirreza",
    "last_name": "kazemi",
    "age": 21,
}
for key,val in  user_0.items():
    print(f"\nKey: {key}")
    print(f"Vlaue: {val}")
