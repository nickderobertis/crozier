

import typing

from .admin import Admin
from .oauth import Oauth
from .otp import Otp

EmailAddressVerification = typing.Union[Otp, Admin, Oauth]
