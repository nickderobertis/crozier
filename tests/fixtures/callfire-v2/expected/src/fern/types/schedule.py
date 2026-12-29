

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .local_date import LocalDate
from .local_time import LocalTime


class Schedule(UniversalBaseModel):
    """
    A campaign schedule
    """

    campaign_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="campaignId"), pydantic.Field(alias="campaignId", description="~")
    ] = None
    """
    ~
    """

    days_of_week: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="daysOfWeek"),
        pydantic.Field(alias="daysOfWeek", description="~"),
    ] = None
    """
    ~
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    start_date: typing_extensions.Annotated[
        typing.Optional[LocalDate], FieldMetadata(alias="startDate"), pydantic.Field(alias="startDate")
    ] = None
    start_time_of_day: typing_extensions.Annotated[
        typing.Optional[LocalTime], FieldMetadata(alias="startTimeOfDay"), pydantic.Field(alias="startTimeOfDay")
    ] = None
    stop_date: typing_extensions.Annotated[
        typing.Optional[LocalDate], FieldMetadata(alias="stopDate"), pydantic.Field(alias="stopDate")
    ] = None
    stop_time_of_day: typing_extensions.Annotated[
        typing.Optional[LocalTime], FieldMetadata(alias="stopTimeOfDay"), pydantic.Field(alias="stopTimeOfDay")
    ] = None
    time_zone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timeZone"), pydantic.Field(alias="timeZone", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
