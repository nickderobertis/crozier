

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IdentityDependency(UniversalBaseModel):
    id: typing_extensions.Annotated[int, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    malid: typing_extensions.Annotated[int, FieldMetadata(alias="MALID"), pydantic.Field(alias="MALID")]
    tmdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TMDBID"), pydantic.Field(alias="TMDBID")]
    tvdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")]
    t_vmaze_id: typing_extensions.Annotated[int, FieldMetadata(alias="TVmazeID"), pydantic.Field(alias="TVmazeID")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
