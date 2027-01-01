

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.metrics_mapping import MetricsMapping


class GetTopologiesByIdMappingSourcesResponseItem(UniversalBaseModel):
    source_id: typing_extensions.Annotated[str, FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")]
    source_name: typing_extensions.Annotated[str, FieldMetadata(alias="sourceName"), pydantic.Field(alias="sourceName")]
    priority: int
    mapping: MetricsMapping

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
