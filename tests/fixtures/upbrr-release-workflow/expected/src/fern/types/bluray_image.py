

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlurayImage(UniversalBaseModel):
    kind: typing_extensions.Annotated[str, FieldMetadata(alias="Kind"), pydantic.Field(alias="Kind")]
    url: typing_extensions.Annotated[str, FieldMetadata(alias="URL"), pydantic.Field(alias="URL")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
