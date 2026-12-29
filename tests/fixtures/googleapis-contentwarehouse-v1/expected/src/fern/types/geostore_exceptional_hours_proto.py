

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_business_hours_proto import GeostoreBusinessHoursProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_time_interval_proto import GeostoreTimeIntervalProto


class GeostoreExceptionalHoursProto(UniversalBaseModel):
    """
    An ExceptionalHoursProto holds information about exceptional (non-regular) hours for a business, such as holiday hours.
    """

    hours: typing.Optional[GeostoreBusinessHoursProto] = pydantic.Field(default=None)
    """
    The weekly schedule to be applied for the dates that fall within the range. The schedule may contain hours only for days of the week that occur during the date range specified in the range field.
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this exception.
    """

    range: typing.Optional[GeostoreTimeIntervalProto] = pydantic.Field(default=None)
    """
    The dates for which this exception applies, expressed as a half open interval. For example, an exception that applies for the entire month of December 2015 should have a range December 1, 2015 to January 1, 2016. Any regular hours that start on days in this range are ignored and replaced by the exceptional hours for that day. The TimeIntervalProto for the range must be a fully specified, non-empty, and non-inverted range of dates. Concretely, the requirements are: * the range must be a TYPE_RANGE interval * the interval may not be inverted * the endpoints of the interval must specify a year, month, and day * the day_type of each endpoint must be type DAY_OF_MONTH * the endpoints may not specify hour, minute, second, week, or week_type * the begin endpoint must predate the end endpoint
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
