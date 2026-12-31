

import typing

from .event_full import EventFull
from .event_summary import EventSummary

AttemptEvent = typing.Union[EventFull, EventSummary]
