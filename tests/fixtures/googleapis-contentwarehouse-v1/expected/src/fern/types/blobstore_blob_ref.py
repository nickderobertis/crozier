

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlobstoreBlobRef(UniversalBaseModel):
    """
    A BlobRef is used to refer to a blob in BlobStore. Clients may only manipulate blobs through BlobRefs. BlobRefs should not be sent in the clear outside of Google (for example, encoded in URLs, stored in a client cookie, or referred to in Javascript); for efficiency, the IDs expose internal details of the blobstore (such as machine IPs or cluster names). If clients need to store BlobRefs outside of Google, they must encrypt the BlobRef securely or use an alternative insecure identifier with an id->BlobRef mapping inside our network.
    """

    blob_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="BlobID"), pydantic.Field(alias="BlobID")
    ] = None
    options: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Options"), pydantic.Field(alias="Options")
    ] = None
    ref_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="RefID"), pydantic.Field(alias="RefID")
    ] = None
    shard_bin: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ShardBin"), pydantic.Field(alias="ShardBin")
    ] = None
    size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Size"),
        pydantic.Field(alias="Size", description="Size of the complete blob, in bytes."),
    ] = None
    """
    Size of the complete blob, in bytes.
    """

    source_v2blob_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="SourceV2BlobID"),
        pydantic.Field(alias="SourceV2BlobID", description="The ID of the V2 blob this blob has"),
    ] = None
    """
    The ID of the V2 blob this blob has
    """

    v2read_blob_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="V2ReadBlobToken"),
        pydantic.Field(alias="V2ReadBlobToken", description="Deprecated."),
    ] = None
    """
    Deprecated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
