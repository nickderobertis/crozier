

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_related_entity_cluster_support_transfer_relation import (
    NlpSemanticParsingRelatedEntityClusterSupportTransferRelation,
)
from .nlp_semantic_parsing_related_entity_composed_from_relation import (
    NlpSemanticParsingRelatedEntityComposedFromRelation,
)
from .nlp_semantic_parsing_related_entity_equivalent_relation import NlpSemanticParsingRelatedEntityEquivalentRelation
from .nlp_semantic_parsing_related_entity_mdvc_relation import NlpSemanticParsingRelatedEntityMdvcRelation
from .nlp_semantic_parsing_related_entity_support_transfer_relation import (
    NlpSemanticParsingRelatedEntitySupportTransferRelation,
)


class NlpSemanticParsingRelatedEntity(UniversalBaseModel):
    """
    A message that stores relations between this annotation and another entity. Stores the mid and the kind of relationship. These links may be consumed downstream for various purposes, including support transfer and other business logic. An example is for the Honda Civic entity. It may have an mdvc_relation that is a generalization_of the 2015 Honda Civic entity. So the Honda Civic would have the following: RelatedEntity { mid = 2015 Honda Civic Mid mdvc_relation = GENERALIZATION_OF } It has no equivalent_relation because it is by default NO_EQUIVALENT. The Honda Civic entity might then have a separate relation to the Old Honda Civic entity, as they are considered the same entity, or the following relation: RelatedEntity { mid = Old Honda Civic Mid equivalent_relation = EQUIVALENT }
    """

    cluster_support_transfer_relation: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingRelatedEntityClusterSupportTransferRelation],
        FieldMetadata(alias="clusterSupportTransferRelation"),
        pydantic.Field(
            alias="clusterSupportTransferRelation",
            description="Denotes whether or not the related entity is derived from cluster support transfer.",
        ),
    ] = None
    """
    Denotes whether or not the related entity is derived from cluster support transfer.
    """

    composed_from_relation: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingRelatedEntityComposedFromRelation],
        FieldMetadata(alias="composedFromRelation"),
        pydantic.Field(
            alias="composedFromRelation",
            description="Denotes whether or not the related entity composes a compound entity together with other related entities.",
        ),
    ] = None
    """
    Denotes whether or not the related entity composes a compound entity together with other related entities.
    """

    equivalent_relation: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingRelatedEntityEquivalentRelation],
        FieldMetadata(alias="equivalentRelation"),
        pydantic.Field(
            alias="equivalentRelation",
            description="Whether or not the given mid is related to the other mid. Equivalent mids are usually mutually exclusive with other kinds of relations.",
        ),
    ] = None
    """
    Whether or not the given mid is related to the other mid. Equivalent mids are usually mutually exclusive with other kinds of relations.
    """

    mdvc_relation: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingRelatedEntityMdvcRelation],
        FieldMetadata(alias="mdvcRelation"),
        pydantic.Field(alias="mdvcRelation", description="The mdvc relation with the related mid."),
    ] = None
    """
    The mdvc relation with the related mid.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mid that is related.
    """

    support_transfer_relation: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingRelatedEntitySupportTransferRelation],
        FieldMetadata(alias="supportTransferRelation"),
        pydantic.Field(
            alias="supportTransferRelation",
            description="Denotes whether or not there was support transfer between the two entities.",
        ),
    ] = None
    """
    Denotes whether or not there was support transfer between the two entities.
    """

    target_is_stbr_source: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="targetIsStbrSource"),
        pydantic.Field(
            alias="targetIsStbrSource",
            description="Set if the related entity is the source of an STBR rule and the target is not this one.",
        ),
    ] = None
    """
    Set if the related entity is the source of an STBR rule and the target is not this one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
