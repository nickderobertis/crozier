

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_dimension_comparison_proto_comparison_operator import GeostoreDimensionComparisonProtoComparisonOperator
from .geostore_dimension_proto import GeostoreDimensionProto


class GeostoreDimensionComparisonProto(UniversalBaseModel):
    """
    A dimension value tagged with a comparison operator. This can be used for height, width, or length.
    """

    comparison_operator: typing_extensions.Annotated[
        typing.Optional[GeostoreDimensionComparisonProtoComparisonOperator],
        FieldMetadata(alias="comparisonOperator"),
        pydantic.Field(alias="comparisonOperator"),
    ] = None
    dimension_with_unit: typing_extensions.Annotated[
        typing.Optional[GeostoreDimensionProto],
        FieldMetadata(alias="dimensionWithUnit"),
        pydantic.Field(alias="dimensionWithUnit"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
