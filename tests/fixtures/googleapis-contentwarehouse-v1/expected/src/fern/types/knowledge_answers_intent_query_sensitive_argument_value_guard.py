

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard(UniversalBaseModel):
    do_not_use_debug_only_decrypted_value: typing_extensions.Annotated[
        typing.Optional["KnowledgeAnswersIntentQueryArgumentValue"],
        FieldMetadata(alias="doNotUseDebugOnlyDecryptedValue"),
        pydantic.Field(
            alias="doNotUseDebugOnlyDecryptedValue",
            description="Decrypted and deserialized contents of |encrypted_value|. This field should never be populated in prod. This is only provided for easier human inspection when using dev builds (dev keys are public).",
        ),
    ] = None
    """
    Decrypted and deserialized contents of |encrypted_value|. This field should never be populated in prod. This is only provided for easier human inspection when using dev builds (dev keys are public).
    """

    encrypted_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptedValue"),
        pydantic.Field(alias="encryptedValue", description="Encrypted protobuffer of type ArgumentValue."),
    ] = None
    """
    Encrypted protobuffer of type ArgumentValue.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_answers_intent_query_argument import KnowledgeAnswersIntentQueryArgument
from .knowledge_answers_intent_query_argument_value import KnowledgeAnswersIntentQueryArgumentValue
from .knowledge_answers_intent_query_function_call import KnowledgeAnswersIntentQueryFunctionCall
from .knowledge_answers_intent_query_function_call_signals import KnowledgeAnswersIntentQueryFunctionCallSignals

update_forward_refs(
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
    KnowledgeAnswersIntentQueryArgument=KnowledgeAnswersIntentQueryArgument,
    KnowledgeAnswersIntentQueryArgumentValue=KnowledgeAnswersIntentQueryArgumentValue,
    KnowledgeAnswersIntentQueryFunctionCall=KnowledgeAnswersIntentQueryFunctionCall,
    KnowledgeAnswersIntentQueryFunctionCallSignals=KnowledgeAnswersIntentQueryFunctionCallSignals,
)
