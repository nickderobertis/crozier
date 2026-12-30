

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_collection_score import KnowledgeAnswersIntentQueryCollectionScore


class KnowledgeAnswersIntentQueryCollectionMembership(UniversalBaseModel):
    """
    A message representing the collection membership of an entity.
    """

    collection_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="collectionId"),
        pydantic.Field(alias="collectionId", description="Human readable id of the collection."),
    ] = None
    """
    Human readable id of the collection.
    """

    collection_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="collectionMid"),
        pydantic.Field(
            alias="collectionMid", description="Identifier of the collection, usually a MID (/m/xyz or /g/zyw)."
        ),
    ] = None
    """
    Identifier of the collection, usually a MID (/m/xyz or /g/zyw).
    """

    collection_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="collectionScore"),
        pydantic.Field(alias="collectionScore", description="The collection score for a entity."),
    ] = None
    """
    The collection score for a entity.
    """

    score: typing.Optional[typing.List[KnowledgeAnswersIntentQueryCollectionScore]] = pydantic.Field(default=None)
    """
    Different types of scores for the collection. Each score type has at most one score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
