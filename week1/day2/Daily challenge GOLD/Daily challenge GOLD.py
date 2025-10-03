from datetime import datetime
birthdate_str=input(" bird: ")
birthdate = datetime.strptime(birthdate_str,"%d/%m/%Y")
today = datetime.today()
age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))