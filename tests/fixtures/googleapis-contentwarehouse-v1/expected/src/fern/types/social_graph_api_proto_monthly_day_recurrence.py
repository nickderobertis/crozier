

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoMonthlyDayRecurrence(UniversalBaseModel):
    """
    Pattern for a MONTHLY recurrence. This Monthly reccurence supports: 1. Absolute days of the month (i.e. the 1st and 15th) 2. Relative day from the end of the month (i.e. -1 for last day, -2 for second-to-last day). Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService)
    """

    month_day: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="monthDay"),
        pydantic.Field(
            alias="monthDay",
            description="Absolute day of the month (if positive) or relative day from the end of the month (if negative). Example: 2nd and 20th of the month [2, 20]. Example: Last day of the month [-1]. Positive values should correspond to actual calendar day number (indexing starts at 1).",
        ),
    ] = None
    """
    Absolute day of the month (if positive) or relative day from the end of the month (if negative). Example: 2nd and 20th of the month [2, 20]. Example: Last day of the month [-1]. Positive values should correspond to actual calendar day number (indexing starts at 1).
    """

    use_last_day_if_month_day_past_end: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useLastDayIfMonthDayPastEnd"),
        pydantic.Field(
            alias="useLastDayIfMonthDayPastEnd",
            description="If true, month_day beyond the end of month (i.e. month_day=31 in February) will default to the last day of the month.",
        ),
    ] = None
    """
    If true, month_day beyond the end of month (i.e. month_day=31 in February) will default to the last day of the month.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
