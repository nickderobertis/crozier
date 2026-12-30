

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_count_comparison_proto_comparison_operator import GeostoreCountComparisonProtoComparisonOperator


class GeostoreCountComparisonProto(UniversalBaseModel):
    """
    A count value tagged with a comparison operator. This can be used for axle count, trailer count, etc.
    """

    comparison_operator: typing_extensions.Annotated[
        typing.Optional[GeostoreCountComparisonProtoComparisonOperator],
        FieldMetadata(alias="comparisonOperator"),
        pydantic.Field(alias="comparisonOperator"),
    ] = None
    count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
