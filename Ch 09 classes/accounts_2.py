from admin_privileges import *

amir = Admin("amir", "kazemi")
amir.privilege = Privilege(["delete accounts"])
amir.greet_user()
amir.privilege.describe_privilege()
