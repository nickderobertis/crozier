

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExternalIdOverrides(UniversalBaseModel):
    imdbid: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")
    ] = None
    malid: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="MALID"), pydantic.Field(alias="MALID")
    ] = None
    tmdbid: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="TMDBID"), pydantic.Field(alias="TMDBID")
    ] = None
    tvdbid: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")
    ] = None
    t_vmaze_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="TVmazeID"), pydantic.Field(alias="TVmazeID")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
