

import typing

from .account_record import AccountRecord
from .message_record import MessageRecord

GetQueryIdResponse = typing.Union[AccountRecord, MessageRecord]
