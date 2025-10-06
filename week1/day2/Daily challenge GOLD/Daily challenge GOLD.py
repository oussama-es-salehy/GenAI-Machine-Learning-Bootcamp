from datetime import datetime

birthdate_str = input("Enter your birthdate (DD/MM/YYYY): ")
birthdate = datetime.strptime(birthdate_str, "%d/%m/%Y")

today = datetime.today()
age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))

candles = age % 10
year = birthdate.year
is_leap = (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))

cake = f"""
    
        {'i' * candles}
    {'_' * (candles + 6)}
    |:H:a:p:p:y:|
       {'_' * (candles + 6)}
   |              |
|^^^^^^^^^^^^^^^^^^^^|
|  :B:i:r:t:h:d:a:y: |
|                    |
~~~~~~~~~~~~~~~~~~~~~
"""

# 6️⃣ Print cake(s)
if is_leap:
    print(cake * 2)
else:
    print(cake)
