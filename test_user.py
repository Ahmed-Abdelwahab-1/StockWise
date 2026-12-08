
from models.user import User


user = User(
    "Ahmed Mohamed",
    "ahmed",
    "sample_hash",
    "admin"
)

assert user.full_name == "Ahmed Mohamed"
assert user.username == "ahmed"
assert user.role == "admin"
assert user.user_id is None

user.set_user_id(1)

assert user.user_id == 1

print(user)
print("[PASS] User creation")
print("[PASS] User ID assignment")

# Invalid role
try:
    User("Ahmed", "ahmed", "sample_hash", "manager")
    assert False
except ValueError:
    print("[PASS] Invalid role validation")

# Empty username
try:
    User("Ahmed", "", "sample_hash")
    assert False
except ValueError:
    print("[PASS] Empty username validation")

print("\nAll User tests passed!")
