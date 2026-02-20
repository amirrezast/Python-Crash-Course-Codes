rivers = {
    "nile": "egypt",
    "karoon": "iran",
    "amazon river": "america", 
}

for kilid in rivers.keys():
    print(f"{kilid.title()} runs through {rivers[kilid].title()}")
    
for kilid in rivers.keys():
    print(kilid.title())
    
for value in rivers.values():
    print(value.title())