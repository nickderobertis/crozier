

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_identifier_id_type import KnowledgeAnswersIntentQueryIdentifierIdType


class KnowledgeAnswersIntentQueryIdentifier(UniversalBaseModel):
    """
    Identifiers are references to a specific entity of a specified type, such as a TIMER_ID XXX. For more backround and uses see go/grounding-common-ids.
    """

    id: typing.Optional[str] = None
    id_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryIdentifierIdType],
        FieldMetadata(alias="idType"),
        pydantic.Field(alias="idType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
