

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_date_time_proto import GeostoreDateTimeProto


class GeostoreTemporaryClosureProto(UniversalBaseModel):
    """
    This protocol buffer stores information related to temporary closure of a feature. The only allowed precisions for a date is PRECISION_DAY. DateTimeProto.seconds should have the lowest legal value for the desired date/time and precision. E.g. for PRECISION_MONTH, 2019-02-15 21:10:30 is not valid, it should be 2019-02-01 00:00:00 instead. NOTE: Each date is stored in UTC but should be interpreted as being in the local timezone. So clients should convert the DateTimeProto to local (civil) time using UTC+0, and then treat the result as local to the feature.
    """

    end_as_of_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="endAsOfDate"),
        pydantic.Field(
            alias="endAsOfDate",
            description="The latest when this closure may end, if the exact date is unknown. If set, the feature is operational again no later than this date.",
        ),
    ] = None
    """
    The latest when this closure may end, if the exact date is unknown. If set, the feature is operational again no later than this date.
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="endDate"),
        pydantic.Field(alias="endDate", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    start_as_of_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="startAsOfDate"),
        pydantic.Field(
            alias="startAsOfDate",
            description="The latest when this closure may start, if the exact date is unknown. If set, the feature is temporarily closed starting no later than this date.",
        ),
    ] = None
    """
    The latest when this closure may start, if the exact date is unknown. If set, the feature is temporarily closed starting no later than this date.
    """

    start_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="startDate"),
        pydantic.Field(alias="startDate", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
