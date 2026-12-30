

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bandwidth_schedule_properties_days_item import BandwidthSchedulePropertiesDaysItem


class BandwidthScheduleProperties(UniversalBaseModel):
    """
    The properties of the bandwidth schedule.
    """

    days: typing.List[BandwidthSchedulePropertiesDaysItem] = pydantic.Field()
    """
    The days of the week when this schedule is applicable.
    """

    rate_in_mbps: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="rateInMbps"),
        pydantic.Field(alias="rateInMbps", description="The bandwidth rate in Mbps."),
    ]
    """
    The bandwidth rate in Mbps.
    """

    start: str = pydantic.Field()
    """
    The start time of the schedule in UTC.
    """

    stop: str = pydantic.Field()
    """
    The stop time of the schedule in UTC.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
