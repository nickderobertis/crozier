

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_saft_entity_info_mention_type import VideoContentSearchSaftEntityInfoMentionType


class VideoContentSearchSaftEntityInfo(UniversalBaseModel):
    """
    Saft named-entities info for a given topic.
    """

    canonical_entity_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalEntityName"),
        pydantic.Field(alias="canonicalEntityName", description="Representative canonical name for the entity."),
    ] = None
    """
    Representative canonical name for the entity.
    """

    entity_salience: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="entitySalience"),
        pydantic.Field(
            alias="entitySalience",
            description="Score indicating the saliency (centrality) of this entity to the original_text.",
        ),
    ] = None
    """
    Score indicating the saliency (centrality) of this entity to the original_text.
    """

    entity_type_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityTypeName"),
        pydantic.Field(
            alias="entityTypeName",
            description='The type name, like "/saft/person", "/saft/art". See README.entity-types for the inventory of SAFT type tags.',
        ),
    ] = None
    """
    The type name, like "/saft/person", "/saft/art". See README.entity-types for the inventory of SAFT type tags.
    """

    mention_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mentionText"),
        pydantic.Field(
            alias="mentionText", description="Representative entity name mention extracted from original_text."
        ),
    ] = None
    """
    Representative entity name mention extracted from original_text.
    """

    mention_type: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchSaftEntityInfoMentionType],
        FieldMetadata(alias="mentionType"),
        pydantic.Field(alias="mentionType", description="SAFT Mention type."),
    ] = None
    """
    SAFT Mention type.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Freebase MID for entity if this the saft entity corresponds to a Webref KG mid. This field is not always populated and is taken from FREEBASE_MID mid in EntityProfile in the saft entity annotation.
    """

    original_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalText"),
        pydantic.Field(
            alias="originalText",
            description="The original input text (e.g. the anchor text) where the saft entity annotation was run on.",
        ),
    ] = None
    """
    The original input text (e.g. the anchor text) where the saft entity annotation was run on.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
