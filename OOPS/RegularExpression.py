# import re
# text="My Number is 9876543210"
# result=re.findall("[0-9]",text)
# print(result)

import re
text="My Age is 20"
result=re.findall(r"\d+",text)
print(result)