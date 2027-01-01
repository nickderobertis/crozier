

import typing

from .update_schedule_update_schedule_anti_virus_recurring_daily import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringDaily,
)
from .update_schedule_update_schedule_anti_virus_recurring_hourly import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringHourly,
)
from .update_schedule_update_schedule_anti_virus_recurring_none import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringNone,
)
from .update_schedule_update_schedule_anti_virus_recurring_weekly import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringWeekly,
)

UpdateScheduleUpdateScheduleAntiVirusRecurring = typing.Union[
    UpdateScheduleUpdateScheduleAntiVirusRecurringNone,
    UpdateScheduleUpdateScheduleAntiVirusRecurringHourly,
    UpdateScheduleUpdateScheduleAntiVirusRecurringDaily,
    UpdateScheduleUpdateScheduleAntiVirusRecurringWeekly,
]
