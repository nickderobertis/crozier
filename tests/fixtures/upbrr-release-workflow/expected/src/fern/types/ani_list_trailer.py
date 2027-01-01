

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AniListTrailer(UniversalBaseModel):
    id: typing_extensions.Annotated[str, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    site: typing_extensions.Annotated[str, FieldMetadata(alias="Site"), pydantic.Field(alias="Site")]
    thumbnail: typing_extensions.Annotated[str, FieldMetadata(alias="Thumbnail"), pydantic.Field(alias="Thumbnail")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
