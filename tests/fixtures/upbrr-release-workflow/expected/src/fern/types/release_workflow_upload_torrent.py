

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadTorrent(UniversalBaseModel):
    info_hash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="infoHash"), pydantic.Field(alias="infoHash")
    ] = None
    max_piece_size_mi_b: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxPieceSizeMiB"), pydantic.Field(alias="maxPieceSizeMiB")
    ] = None
    no_hash: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noHash"), pydantic.Field(alias="noHash")
    ] = None
    rehash: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
