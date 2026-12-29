

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageRepositoryAmarnaSignalsBlobInfo(UniversalBaseModel):
    signals_blob_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="signalsBlobId"),
        pydantic.Field(
            alias="signalsBlobId",
            description="Blob id for AmarnaSignalsBlob (see `Blob proto` section of go/revisit-frame-level-signals-amarna).",
        ),
    ] = None
    """
    Blob id for AmarnaSignalsBlob (see `Blob proto` section of go/revisit-frame-level-signals-amarna).
    """

    signals_blob_update_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="signalsBlobUpdateTimestamp"),
        pydantic.Field(
            alias="signalsBlobUpdateTimestamp",
            description="Additional timestamp field for when the blob is written/updated, serving as the dirty field to help checksum-based update push (see `Dirty field` section in go/revisit-frame-level-signals-amarna).",
        ),
    ] = None
    """
    Additional timestamp field for when the blob is written/updated, serving as the dirty field to help checksum-based update push (see `Dirty field` section in go/revisit-frame-level-signals-amarna).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
