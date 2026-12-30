

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_saft_signals_entity_type import KnowledgeAnswersIntentQuerySaftSignalsEntityType
from .knowledge_answers_intent_query_saft_signals_number import KnowledgeAnswersIntentQuerySaftSignalsNumber


class KnowledgeAnswersIntentQuerySaftSignals(UniversalBaseModel):
    """
    Signals derived from overlapping saft annotations.
    """

    entity_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQuerySaftSignalsEntityType],
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType"),
    ] = None
    is_head_of_intent: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isHeadOfIntent"), pydantic.Field(alias="isHeadOfIntent")
    ] = None
    is_verb: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVerb"),
        pydantic.Field(
            alias="isVerb", description="Saft often marks verbs as head of intent and we may want to ignore those."
        ),
    ] = None
    """
    Saft often marks verbs as head of intent and we may want to ignore those.
    """

    number: typing.Optional[KnowledgeAnswersIntentQuerySaftSignalsNumber] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
