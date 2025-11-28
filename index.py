"""
Challenge :- Daily Learning Journal Logger

Build a Python Script that allows you to maintain a daily learning journal. Each entry will be saved into '.txt' file along the a timestamp

Your Program should

1. Ask the user what they learned today.
2. Add the enrty to a file called learning_journal.txt
3. Each Entry should include the date and time was written
4. The journal should **append** new entries rather than overwrite

Bonus:
1. Add an optional rating (1-5) for how productive day was.
2. show a confirmation message after saving the entry
3. Make sure the format is clean and easy to read when openig the file

Example:-
📅 2025-06-14 10:45AM
Today I learned about how list comprehensions work in python
⭐ Productivvity rating 4/5

"""
from datetime import datetime
from pydantic import BaseModel, field_validator
from typing import Optional
import os

class Validate_data(BaseModel):
    user_learning:str
    productivity: Optional[int]
    @field_validator('productivity')
    def productivity(cls,v):
        if v>5 or v<0:
            raise ValueError("Please enter a productivity value from 1 to 5")
        return v

try:
    user_learning = input("What you learned today ? ").strip()
    productivity = int(input("how would you rate yourself from 1 to 5 as an productive day ? "))

    check_data = Validate_data(user_learning=user_learning,productivity = productivity)

    current_time = datetime.now().time().strftime("%H:%M %p")
    date = datetime.now().date()
    journal_entry = f"\n\n{"*" * 80}\n 📅 {date} {current_time} \n {user_learning}\n ⭐ Productivvity rating is  {productivity} \n\n{"*" * 80}"
    if not os.path.exists('learning_journal.txt'):
        with open("learning_journal.txt",'w', encoding='utf-8') as file:
            file.write(journal_entry)

    else:
        with open("learning_journal.txt",'a',encoding='utf-8') as file:
          file.write(journal_entry)
    
    print("data saved in file!")

except:
    print("Please enter a proper data! ")



