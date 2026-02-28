from functools import wraps

from addressBook import AddressBook, Record

def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e)
        except KeyError:
            return "Contact not found."
        except IndexError as e:
            return str(e) if str(e) else "Enter the argument for the command."

    return inner

def require_args(args, count):
    if len(args) < count:
        raise IndexError(f"Expected {count} argument(s).")

@input_error
def add_contact(args, book: AddressBook):
    require_args(args, 2)
    
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."

    if phone:
        record.add_phone(phone)
        
    return message

@input_error
def change_contact(args, book: AddressBook):
    require_args(args, 3)
    name, old_phone, new_phone, *_ = args

    record = book.find(name)
    if record is None:
        raise KeyError
    
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."

@input_error
def show_phones(args, book: AddressBook):
    require_args(args, 1)
    name, *_ = args
    
    record = book.find(name)
    if record is None:
        raise KeyError
    
    return ", ".join(p.value for p in record.phones) or "No phones."

@input_error
def show_all(_args, book: AddressBook):
    if not book.data:
        return "No contacts found."
    
    return "\n".join(str(record) for record in book.data.values())

@input_error
def add_birthday(args, book: AddressBook):
    require_args(args, 2)
    name, birthday, *_ = args

    record = book.find(name)
    if record is None:
        raise KeyError

    if birthday:
        record.add_birthday(birthday)

    return "Birthday added."

@input_error
def show_birthday(args, book: AddressBook):
    require_args(args, 1)
    name, *_ = args

    record = book.find(name)
    if record is None:
        raise KeyError

    if record.birthday is None:
        return "Birthday not set."

    return record.birthday.value.strftime('%d.%m.%Y')

@input_error
def birthdays(_args, book: AddressBook):
    upcoming_birthdays = book.get_upcoming_birthdays()
    if not upcoming_birthdays:
        return "No upcoming birthdays."
    
    return "\n".join(f"{b['name']}: {b['congratulation_date']}" for b in upcoming_birthdays)
