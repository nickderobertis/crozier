

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleInternalAppsWaldoV1AlphaAvailabilityPeriod(UniversalBaseModel):
    """
    Represents the information about user's working hours during one day. Note that a period on Monday from 18:00 - 00:00 is represented as a triplet (1, 1080, 1440).
    """

    day_of_week: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dayOfWeek"),
        pydantic.Field(alias="dayOfWeek", description="Day of week, 0 for Sunday, 1 for Monday, ..."),
    ] = None
    """
    Day of week, 0 for Sunday, 1 for Monday, ...
    """

    period_end_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodEndMinutes"),
        pydantic.Field(
            alias="periodEndMinutes", description="Period end, in minutes from the start of the day, exclusive."
        ),
    ] = None
    """
    Period end, in minutes from the start of the day, exclusive.
    """

    period_start_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodStartMinutes"),
        pydantic.Field(
            alias="periodStartMinutes", description="Period start, in minutes from the start of the day, inclusive."
        ),
    ] = None
    """
    Period start, in minutes from the start of the day, inclusive.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
