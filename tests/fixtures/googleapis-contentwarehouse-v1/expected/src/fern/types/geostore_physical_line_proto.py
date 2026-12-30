

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_painted_element_logical_color_proto import GeostorePaintedElementLogicalColorProto
from .geostore_physical_line_proto_material_item import GeostorePhysicalLineProtoMaterialItem
from .geostore_physical_line_proto_pattern import GeostorePhysicalLineProtoPattern


class GeostorePhysicalLineProto(UniversalBaseModel):
    """
    Describes a single physical marker line. NOTE: PhysicalLineProto could be compared against one another by canonicalizing them via GetCanonicalPhysicalLine() in google3/geostore/base/internal/lane_marker.cc. Any fields that don't contribute to the definition of a physical line in the real world should be bundled with the annotative fields near the bottom and excluded in GetCanonicalPhysicalLine(). LINT.IfChange
    """

    dash_length_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dashLengthMeters"),
        pydantic.Field(alias="dashLengthMeters", description="Applicable for DASHED and DOTTED_DASHED lines."),
    ] = None
    """
    Applicable for DASHED and DOTTED_DASHED lines.
    """

    gap_color: typing_extensions.Annotated[
        typing.Optional[GeostorePaintedElementLogicalColorProto],
        FieldMetadata(alias="gapColor"),
        pydantic.Field(
            alias="gapColor",
            description="This should be rarely needed, but can represent patterns of alternating colors.",
        ),
    ] = None
    """
    This should be rarely needed, but can represent patterns of alternating colors.
    """

    gap_length_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="gapLengthMeters"),
        pydantic.Field(alias="gapLengthMeters", description="Applicable for DASHED, DOTTED, and DOTTED_DASHED lines."),
    ] = None
    """
    Applicable for DASHED, DOTTED, and DOTTED_DASHED lines.
    """

    material: typing.Optional[typing.List[GeostorePhysicalLineProtoMaterialItem]] = None
    paint_color: typing_extensions.Annotated[
        typing.Optional[GeostorePaintedElementLogicalColorProto],
        FieldMetadata(alias="paintColor"),
        pydantic.Field(alias="paintColor", description="Color for the painted elements. Applicable to all types."),
    ] = None
    """
    Color for the painted elements. Applicable to all types.
    """

    pattern: typing.Optional[GeostorePhysicalLineProtoPattern] = None
    physical_line_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="physicalLineToken"),
        pydantic.Field(
            alias="physicalLineToken",
            description="A token that can be used to identify the version of the data about this marker line.",
        ),
    ] = None
    """
    A token that can be used to identify the version of the data about this marker line.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
