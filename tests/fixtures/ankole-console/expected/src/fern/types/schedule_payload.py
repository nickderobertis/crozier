

import typing

SchedulePayload = typing.Dict[str, typing.Any]
"""
Standing input of every fire. `task` is the self-contained instruction of a direct-Agent schedule; it is required unless an automation job consumes the trigger. Other keys pass through unchanged.
"""
