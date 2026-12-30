

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefMentionComponent(UniversalBaseModel):
    """
    Reference to a component of a compound mention. Next available tag: 5
    """

    entity_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entityIndex"),
        pydantic.Field(
            alias="entityIndex",
            description="The indices to identify the entity within the WebrefEntities.entities, the segment within its EntityAnnotations.segment_mentions, and the mention within that segment. entity_index is always guaranteed to be set, but segment_mentions_index and mention_index are omitted if the component reference is implicit.",
        ),
    ] = None
    """
    The indices to identify the entity within the WebrefEntities.entities, the segment within its EntityAnnotations.segment_mentions, and the mention within that segment. entity_index is always guaranteed to be set, but segment_mentions_index and mention_index are omitted if the component reference is implicit.
    """

    is_head_component: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHeadComponent"),
        pydantic.Field(
            alias="isHeadComponent",
            description="The source of the compound has designated this component as the head. Only one of the components can be a head, but it's possible none are.",
        ),
    ] = None
    """
    The source of the compound has designated this component as the head. Only one of the components can be a head, but it's possible none are.
    """

    mention_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="mentionIndex"), pydantic.Field(alias="mentionIndex")
    ] = None
    segment_mentions_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="segmentMentionsIndex"), pydantic.Field(alias="segmentMentionsIndex")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
