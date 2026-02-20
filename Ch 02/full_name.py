first_name = "amirreza"
last_name = "kazemi"
full_name = f"{first_name} {last_name}"

print(full_name)
print(f"Hello, {full_name}")
print(f"Hello, {full_name.title()}")

message = f"Hello, dear {full_name.title()}"
print(message)

print(f"\t{full_name.title()}")
print(f"{first_name.title()}\n{last_name.title()}")
print(f"{first_name.title()}\n\t{last_name}")
print("Languages:\n\tpython\n\tc\n\tjavascrip")

name = "     Parsa    "
print(f'{name}Kazemi')
print(f'{name.rstrip()}Kazemi')
print(f'{name.lstrip()}Kazemi')
print(f'{name.strip()}Kazemi')
name = name.strip()
print(name)
