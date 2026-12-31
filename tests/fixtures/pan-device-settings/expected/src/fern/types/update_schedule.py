

import typing

from .update_schedule_device import UpdateScheduleDevice
from .update_schedule_folder import UpdateScheduleFolder
from .update_schedule_snippet import UpdateScheduleSnippet

UpdateSchedule = typing.Union[UpdateScheduleFolder, UpdateScheduleSnippet, UpdateScheduleDevice]
