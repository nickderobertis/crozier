

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudDocumentaiV1DocumentShardInfo(UniversalBaseModel):
    """
    For a large document, sharding may be performed to produce several document shards. Each document shard contains this field to detail which shard it is.
    """

    shard_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shardCount"),
        pydantic.Field(alias="shardCount", description="Total number of shards."),
    ] = None
    """
    Total number of shards.
    """

    shard_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shardIndex"),
        pydantic.Field(alias="shardIndex", description="The 0-based index of this shard."),
    ] = None
    """
    The 0-based index of this shard.
    """

    text_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textOffset"),
        pydantic.Field(
            alias="textOffset",
            description="The index of the first character in Document.text in the overall document global text.",
        ),
    ] = None
    """
    The index of the first character in Document.text in the overall document global text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
