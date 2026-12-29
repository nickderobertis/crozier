

import typing

from ...types.log_entry_extra_response import LogEntryExtraResponse
from ...types.log_entry_response import LogEntryResponse

EntriesGetLogEntryResponse = typing.Union[LogEntryResponse, LogEntryExtraResponse]
