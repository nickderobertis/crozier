

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .prepared_attachment_out_kind import PreparedAttachmentOutKind


class PreparedAttachmentOut(UniversalBaseModel):
    """
    Browser-visible metadata; preprocessed content remains server-side.
    """

    id: str
    filename: str
    kind: PreparedAttachmentOutKind
    media_type: typing_extensions.Annotated[str, FieldMetadata(alias="mediaType"), pydantic.Field(alias="mediaType")]
    size: int
    page_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pageCount"), pydantic.Field(alias="pageCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
