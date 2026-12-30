

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_road_conditional_proto import GeostoreRoadConditionalProto
from .geostore_speed_limit_proto_category import GeostoreSpeedLimitProtoCategory
from .geostore_speed_limit_proto_source_type import GeostoreSpeedLimitProtoSourceType
from .geostore_speed_proto import GeostoreSpeedProto
from .geostore_unlimited_speed_proto import GeostoreUnlimitedSpeedProto
from .geostore_variable_speed_proto import GeostoreVariableSpeedProto


class GeostoreSpeedLimitProto(UniversalBaseModel):
    """
    A speed limit, containing both the limit and the conditions in which it applies.
    """

    category: typing.Optional[GeostoreSpeedLimitProtoCategory] = pydantic.Field(default=None)
    """
    The type of speed limit.
    """

    condition: typing.Optional[typing.List[GeostoreRoadConditionalProto]] = pydantic.Field(default=None)
    """
    The conditions under which this speed limit is applicable. If multiple conditions are set, at least one of them must be true.
    """

    source_type: typing_extensions.Annotated[
        typing.Optional[GeostoreSpeedLimitProtoSourceType],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(alias="sourceType", description="The source of the speed limit."),
    ] = None
    """
    The source of the speed limit.
    """

    speed_with_unit: typing_extensions.Annotated[
        typing.Optional[GeostoreSpeedProto],
        FieldMetadata(alias="speedWithUnit"),
        pydantic.Field(alias="speedWithUnit", description="A constant speed limit."),
    ] = None
    """
    A constant speed limit.
    """

    unlimited_speed: typing_extensions.Annotated[
        typing.Optional[GeostoreUnlimitedSpeedProto],
        FieldMetadata(alias="unlimitedSpeed"),
        pydantic.Field(
            alias="unlimitedSpeed",
            description="A speed limit with no limit value. When there is no speed limit in place.",
        ),
    ] = None
    """
    A speed limit with no limit value. When there is no speed limit in place.
    """

    variable_speed: typing_extensions.Annotated[
        typing.Optional[GeostoreVariableSpeedProto],
        FieldMetadata(alias="variableSpeed"),
        pydantic.Field(
            alias="variableSpeed",
            description="A dynamic speed limit that can vary within a range of values based on road conditions.",
        ),
    ] = None
    """
    A dynamic speed limit that can vary within a range of values based on road conditions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
