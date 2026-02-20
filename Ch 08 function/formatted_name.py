from formatted_name_function import get_formatted_name


users = {
    "amierrza": ["kazemi"],
    "parsa": ["ghorban", "kazemi"],
    "goli": ["ghayat"],
    "ali": ["fathi"]
}

users_full_name = []
for name, last_name in users.items():
    if len(last_name) == 2:
        users_full_name.append(get_formatted_name(
            name, last_name[1], last_name[0]))
    elif len(last_name) == 1:
        users_full_name.append(get_formatted_name(name, last_name[0]))

print(users_full_name)
