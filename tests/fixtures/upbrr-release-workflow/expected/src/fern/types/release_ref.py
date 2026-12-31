

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .prepared_generation import PreparedGeneration


class ReleaseRef(UniversalBaseModel):
    generation: typing_extensions.Annotated[
        PreparedGeneration, FieldMetadata(alias="Generation"), pydantic.Field(alias="Generation")
    ]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="SourcePath"), pydantic.Field(alias="SourcePath")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
