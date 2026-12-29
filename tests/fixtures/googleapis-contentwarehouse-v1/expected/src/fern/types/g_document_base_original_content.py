

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GDocumentBaseOriginalContent(UniversalBaseModel):
    """
    The original, unconverted document, typically PDF or Word. Copied from OriginalDoc field of doclogs. Unlike "Content", this does not contain any HTTP headers. The content may be compressed using the same method as "Content". In practice it is only compressed in the Teragoogle index. It is never compressed in docjoins because those are compressed at the sstable level. In doclogs content will only be compressed if the Trawler fetchreply is also compressed--which is currently never and unlikely to change for performance reasons.
    """

    representation: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Representation"), pydantic.Field(alias="Representation")
    ] = None
    uncompressed_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="UncompressedLength"),
        pydantic.Field(alias="UncompressedLength", description="present iff rep is compressed"),
    ] = None
    """
    present iff rep is compressed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
