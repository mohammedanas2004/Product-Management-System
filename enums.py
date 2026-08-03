from enum import Enum
class Role(str, Enum):
    admin = "admin"
    employee = "employee"
    user = "user"
    