

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AniListStudio(UniversalBaseModel):
    id: typing_extensions.Annotated[int, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    site_url: typing_extensions.Annotated[str, FieldMetadata(alias="SiteURL"), pydantic.Field(alias="SiteURL")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
