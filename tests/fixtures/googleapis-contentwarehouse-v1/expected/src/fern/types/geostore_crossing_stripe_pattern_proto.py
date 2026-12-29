

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_crossing_stripe_pattern_proto_border_pattern import GeostoreCrossingStripePatternProtoBorderPattern
from .geostore_crossing_stripe_pattern_proto_stripe_pattern import GeostoreCrossingStripePatternProtoStripePattern
from .geostore_painted_element_logical_color_proto import GeostorePaintedElementLogicalColorProto
from .geostore_physical_line_proto import GeostorePhysicalLineProto


class GeostoreCrossingStripePatternProto(UniversalBaseModel):
    """
    Possible patterns of a crossing stripe (any element that denotes a point on a segment or lane at which the vehicle must stop or yield). These include crosswalks, stop, and yield lines.
    """

    border_line: typing_extensions.Annotated[
        typing.Optional[GeostorePhysicalLineProto],
        FieldMetadata(alias="borderLine"),
        pydantic.Field(alias="borderLine"),
    ] = None
    border_pattern: typing_extensions.Annotated[
        typing.Optional[GeostoreCrossingStripePatternProtoBorderPattern],
        FieldMetadata(alias="borderPattern"),
        pydantic.Field(alias="borderPattern"),
    ] = None
    color: typing.Optional[typing.List[GeostorePaintedElementLogicalColorProto]] = pydantic.Field(default=None)
    """
    Colors found on this crossing.
    """

    stripe_pattern: typing_extensions.Annotated[
        typing.Optional[GeostoreCrossingStripePatternProtoStripePattern],
        FieldMetadata(alias="stripePattern"),
        pydantic.Field(alias="stripePattern"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
