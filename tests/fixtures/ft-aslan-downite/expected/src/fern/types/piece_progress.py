

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PieceProgress(UniversalBaseModel):
    downloaded_byte_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="downloadedByteCount"), pydantic.Field(alias="downloadedByteCount")
    ]
    index: int
    length: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
