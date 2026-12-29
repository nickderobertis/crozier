

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchCaptionEntityDocInfo(UniversalBaseModel):
    """
    Contains information about document appearances of an entity.
    """

    entity_doc_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityDocCount"),
        pydantic.Field(
            alias="entityDocCount", description="The number of documents where this entity was mentioned at least once."
        ),
    ] = None
    """
    The number of documents where this entity was mentioned at least once.
    """

    entity_mention_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityMentionCount"),
        pydantic.Field(
            alias="entityMentionCount",
            description="The number of times the entity was mentioned across the entire corpus.",
        ),
    ] = None
    """
    The number of times the entity was mentioned across the entire corpus.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The entity id.
    """

    total_doc_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalDocCount"),
        pydantic.Field(alias="totalDocCount", description="The number of documents in the corpus."),
    ] = None
    """
    The number of documents in the corpus.
    """

    total_mention_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalMentionCount"),
        pydantic.Field(
            alias="totalMentionCount", description="The number of mentions of any entity across the entire corpus."
        ),
    ] = None
    """
    The number of mentions of any entity across the entire corpus.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
