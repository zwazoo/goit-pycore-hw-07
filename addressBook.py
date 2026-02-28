from collections import UserDict
from datetime import datetime, timedelta
from typing import Optional

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)

class Name(Field):
    def __init__(self, value: str):
        if len(value.strip()) == 0:
            raise ValueError("Name cannot be empty")
        super().__init__(value.strip())

class Phone(Field):
    def __init__(self, value: str):
        if not self.validate_phone(value):
            raise ValueError("Invalid phone number format")
        super().__init__(value)
        
    @staticmethod
    def validate_phone(phone: str) -> bool:
        return phone.isdigit() and len(phone) == 10
    
class Birthday(Field):
    def __init__(self, value: str):
        try:
            input_date = datetime.strptime(value.strip(), '%d.%m.%Y')
            super().__init__(input_date)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone: str):
        phone_obj = Phone(phone)
        if self.find_phone(phone_obj.value):
            raise ValueError("Phone already exists")
        self.phones.append(phone_obj)

    def edit_phone(self, old_phone: str, new_phone: str):
        new_phone_obj = Phone(new_phone)
        for p in self.phones:
            if p.value == old_phone:
                p.value = new_phone_obj.value
                return
        raise ValueError("Phone number not found")

    def remove_phone(self, phone: str):
        self.phones = [p for p in self.phones if p.value != phone]

    def find_phone(self, phone: str):
        for p in self.phones:
            if p.value == phone:
                return p
        return None
    
    def add_birthday(self, birthday: str):
        self.birthday = Birthday(birthday)

    def __str__(self) -> str:
        bday: str = self.birthday.value.strftime('%d.%m.%Y') if self.birthday else 'N/A'
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}, birthday: {bday}"

class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        return self.data.get(name.strip())
    
    def delete(self, name: str):
        if name.strip() in self.data:
            del self.data[name.strip()]

    def get_upcoming_birthdays(self) -> list:
        upcoming_birthdays = []
        today = datetime.today().date()
        end_range_date = today + timedelta(days=7)

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday = record.birthday.value.date()
            this_year_birthday = birthday.replace(year=today.year)

            if this_year_birthday < today:
                this_year_birthday = this_year_birthday.replace(year=today.year + 1)

            # check if the birthday is between today and the end of the 7-day range
            if today <= this_year_birthday <= end_range_date:
                congratulation_date = this_year_birthday
                day_of_week = congratulation_date.weekday()

                # check if the birthday falls on a weekend
                if day_of_week > 4:  
                    congratulation_date = congratulation_date + timedelta(days=(7 - day_of_week))

                upcoming_birthdays.append({
                    'name': record.name.value, 
                    'congratulation_date': congratulation_date.strftime("%d.%m.%Y")
                })

        return upcoming_birthdays
