

import typing

from .session_timeouts_device import SessionTimeoutsDevice
from .session_timeouts_folder import SessionTimeoutsFolder
from .session_timeouts_snippet import SessionTimeoutsSnippet

SessionTimeouts = typing.Union[SessionTimeoutsFolder, SessionTimeoutsSnippet, SessionTimeoutsDevice]
