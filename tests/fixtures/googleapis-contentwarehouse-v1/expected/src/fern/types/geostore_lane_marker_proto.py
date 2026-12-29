

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_barrier_logical_material_proto import GeostoreBarrierLogicalMaterialProto
from .geostore_crossing_stripe_pattern_proto import GeostoreCrossingStripePatternProto
from .geostore_linear_stripe_pattern_proto import GeostoreLinearStripePatternProto


class GeostoreLaneMarkerProto(UniversalBaseModel):
    """
    This proto contains attributes relevant to physical lane markers.
    """

    barrier_materials: typing_extensions.Annotated[
        typing.Optional[GeostoreBarrierLogicalMaterialProto],
        FieldMetadata(alias="barrierMaterials"),
        pydantic.Field(
            alias="barrierMaterials",
            description="If this is a physical barrier marker, represent materials found on the marker.",
        ),
    ] = None
    """
    If this is a physical barrier marker, represent materials found on the marker.
    """

    crossing_pattern: typing_extensions.Annotated[
        typing.Optional[GeostoreCrossingStripePatternProto],
        FieldMetadata(alias="crossingPattern"),
        pydantic.Field(
            alias="crossingPattern",
            description="Pattern border and color for crossing markers. These include crosswalks, stop, and yield lines.",
        ),
    ] = None
    """
    Pattern border and color for crossing markers. These include crosswalks, stop, and yield lines.
    """

    linear_pattern: typing_extensions.Annotated[
        typing.Optional[GeostoreLinearStripePatternProto],
        FieldMetadata(alias="linearPattern"),
        pydantic.Field(
            alias="linearPattern", description="Stripe pattern, spacing, and color for longitudinal markers."
        ),
    ] = None
    """
    Stripe pattern, spacing, and color for longitudinal markers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
