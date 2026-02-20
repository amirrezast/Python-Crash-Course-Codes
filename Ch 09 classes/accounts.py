from user import User, Privilege, Admin

amirreza = User("amirreza", "kazemi")
amirreza.greet_user()

print(f"Login attempts: {amirreza.login_attempts}")
amirreza.increment_login_attempts()
amirreza.increment_login_attempts()
amirreza.increment_login_attempts()
amirreza.increment_login_attempts()
print(f"Login attempts: {amirreza.login_attempts}")

amirreza.reset_login_attempts()
print(f"Login attempts: {amirreza.login_attempts}")

parsa = Admin("parsa", "kazemi")
parsa.privilege = Privilege(["delete servers", "change names to fortnite", "dance"])
parsa.privilege.describe_privilege()
