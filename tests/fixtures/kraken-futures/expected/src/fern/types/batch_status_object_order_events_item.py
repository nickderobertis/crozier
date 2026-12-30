

import typing

from .cancel_event import CancelEvent
from .edit_event import EditEvent
from .execute_event import ExecuteEvent
from .place_event import PlaceEvent
from .place_trigger_event import PlaceTriggerEvent
from .reject_event import RejectEvent

BatchStatusObjectOrderEventsItem = typing.Union[
    PlaceEvent, CancelEvent, EditEvent, RejectEvent, ExecuteEvent, PlaceTriggerEvent
]
