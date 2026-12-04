

import datetime as dt
import typing

from .expiry_expire_after_one import ExpiryExpireAfterOne

ExpiryExpireAfter = typing.Union[dt.datetime, ExpiryExpireAfterOne]
