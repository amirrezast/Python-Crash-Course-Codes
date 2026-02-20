def build_profile(name, last_name, **user_info):
    user_info["First name"] = name
    user_info["Last name"] = last_name
    return user_info

amirrezast = build_profile("amirreza", "kazemi", location = "tehran", religion = "anime", fap = "hanime")

print(amirrezast)