class AgeError (Exception):
    pass
age=15
if age<18:
    raise AgeError("Age Must be 18 or Above")

# class NameError (Exception):
#     pass
# Name=None
# raise NameError("Name is Not Defined")