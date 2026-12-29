

import typing

from .error_log import ErrorLog
from .stream_url import StreamUrl

OutputValueMessage = typing.Union[ErrorLog, StreamUrl, typing.Dict[str, typing.Any], typing.List[typing.Any], str]
