

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_weight_comparison_proto_comparison import GeostoreWeightComparisonProtoComparison
from .geostore_weight_comparison_proto_comparison_operator import GeostoreWeightComparisonProtoComparisonOperator
from .geostore_weight_proto import GeostoreWeightProto


class GeostoreWeightComparisonProto(UniversalBaseModel):
    """
    A weight value tagged with a comparison operator.
    """

    comparison: typing.Optional[GeostoreWeightComparisonProtoComparison] = None
    comparison_operator: typing_extensions.Annotated[
        typing.Optional[GeostoreWeightComparisonProtoComparisonOperator],
        FieldMetadata(alias="comparisonOperator"),
        pydantic.Field(alias="comparisonOperator"),
    ] = None
    weight_with_unit: typing_extensions.Annotated[
        typing.Optional[GeostoreWeightProto],
        FieldMetadata(alias="weightWithUnit"),
        pydantic.Field(alias="weightWithUnit"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
