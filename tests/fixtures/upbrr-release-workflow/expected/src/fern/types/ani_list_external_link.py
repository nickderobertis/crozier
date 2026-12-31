

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AniListExternalLink(UniversalBaseModel):
    language: typing_extensions.Annotated[str, FieldMetadata(alias="Language"), pydantic.Field(alias="Language")]
    site: typing_extensions.Annotated[str, FieldMetadata(alias="Site"), pydantic.Field(alias="Site")]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]
    url: typing_extensions.Annotated[str, FieldMetadata(alias="URL"), pydantic.Field(alias="URL")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
