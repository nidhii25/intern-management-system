import re
from exceptions import InvalidEmailError, InvalidDurationError

def validate_intern(name, email, duration):

    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if not re.match(email_regex, email):
        raise InvalidEmailError(email)

    if not (1 <= duration <= 12):
        raise InvalidDurationError(duration)
        
    return True