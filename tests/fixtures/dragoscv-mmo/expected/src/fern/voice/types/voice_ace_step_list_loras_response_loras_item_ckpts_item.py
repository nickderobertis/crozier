

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class VoiceAceStepListLorasResponseLorasItemCkptsItem(UniversalBaseModel):
    name: str
    abs_path: typing_extensions.Annotated[str, FieldMetadata(alias="absPath"), pydantic.Field(alias="absPath")]
    size_mb: typing_extensions.Annotated[int, FieldMetadata(alias="sizeMB"), pydantic.Field(alias="sizeMB")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
