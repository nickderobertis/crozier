

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1weighted_schema_property import (
    GoogleCloudContentwarehouseV1WeightedSchemaProperty,
)


class GoogleCloudContentwarehouseV1CustomWeightsMetadata(UniversalBaseModel):
    """
    To support the custom weighting across document schemas.
    """

    weighted_schema_properties: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1WeightedSchemaProperty]],
        FieldMetadata(alias="weightedSchemaProperties"),
        pydantic.Field(
            alias="weightedSchemaProperties",
            description="List of schema and property name. Allows a maximum of 10 schemas to be specified for relevance boosting.",
        ),
    ] = None
    """
    List of schema and property name. Allows a maximum of 10 schemas to be specified for relevance boosting.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
