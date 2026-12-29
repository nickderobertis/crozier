

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_schema import JsonSchema


class OutputFormatJsonSchema(UniversalBaseModel):
    schema_: typing_extensions.Annotated[JsonSchema, FieldMetadata(alias="schema"), pydantic.Field(alias="schema")]
    retry_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="retryCount"), pydantic.Field(alias="retryCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
