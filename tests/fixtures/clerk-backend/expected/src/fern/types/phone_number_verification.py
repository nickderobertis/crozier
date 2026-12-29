

import typing

from .admin import Admin
from .otp import Otp

PhoneNumberVerification = typing.Union[Otp, Admin]
