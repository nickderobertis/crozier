

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TorrentOverrides(UniversalBaseModel):
    info_hash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="InfoHash"), pydantic.Field(alias="InfoHash")
    ] = None
    max_piece_size_mi_b: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="MaxPieceSizeMiB"), pydantic.Field(alias="MaxPieceSizeMiB")
    ] = None
    no_hash: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoHash"), pydantic.Field(alias="NoHash")
    ] = None
    rehash: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Rehash"), pydantic.Field(alias="Rehash")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
