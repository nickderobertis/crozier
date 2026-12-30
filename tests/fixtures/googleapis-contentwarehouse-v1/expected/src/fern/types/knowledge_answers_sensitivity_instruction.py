

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_sensitivity_instruction_argument import KnowledgeAnswersSensitivityInstructionArgument
from .knowledge_answers_sensitivity_instruction_intent import KnowledgeAnswersSensitivityInstructionIntent
from .knowledge_answers_sensitivity_instruction_previous_query import (
    KnowledgeAnswersSensitivityInstructionPreviousQuery,
)
from .search_policy_rankable_sensitivity import SearchPolicyRankableSensitivity


class KnowledgeAnswersSensitivityInstruction(UniversalBaseModel):
    """
    Instructions (eg., logging, disambiguation, ads serving) of handling a sensitive intent and its data. LINT.IfChange NextId: 8
    """

    argument: typing.Optional[KnowledgeAnswersSensitivityInstructionArgument] = None
    intent: typing.Optional[KnowledgeAnswersSensitivityInstructionIntent] = None
    legacy_assistant_sensitivity: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivity],
        FieldMetadata(alias="legacyAssistantSensitivity"),
        pydantic.Field(alias="legacyAssistantSensitivity", description="This field is for backward compatibility."),
    ] = None
    """
    This field is for backward compatibility.
    """

    multi_account_allowed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multiAccountAllowed"),
        pydantic.Field(
            alias="multiAccountAllowed",
            description='Controls whether a top-level intent is multi-account approved. NLU will do go/cross-account-understanding only for intents with this bit on. Also, this bit should be propagated to user turn Attentionl Entities to extend protection of cross-account data to next turns. In principle fulfillment services (e.g., Monastery) should only dispatch such intents to multi-account approved fulfillers (schemas), at least when the user has a linked dasher account. The Assistant runtime policy engine should treat a query as dasher data if 1) this bit is true in the string redaction, and 2) the user has a linked dasher account, and apply a more restrictive rule for whitelisting, regardless of the actual account provenance in Sensitivity. Example: [User logged in to their personal gmail account.] Q1: "Schedule a meeting tiltled okr review at 3pm". Assistant: "Should I scheduled it on your xyz@gmail.com account?" Q2: "No, add it to my xyz@bigcorp.com account." We don\'t know Q1 is dasher data until Q2. To prevent leaking of Q1 to non-dasher approved binaries, this bit should be used as a proactive measure. It might introduce some over-triggering (e.g., user says "Yes" in Q2), but is much better than blindly treating every query as dasher, not considering whether it actually triggers any multi-account capable intents or not (see b/164420114 for example).',
        ),
    ] = None
    """
    Controls whether a top-level intent is multi-account approved. NLU will do go/cross-account-understanding only for intents with this bit on. Also, this bit should be propagated to user turn Attentionl Entities to extend protection of cross-account data to next turns. In principle fulfillment services (e.g., Monastery) should only dispatch such intents to multi-account approved fulfillers (schemas), at least when the user has a linked dasher account. The Assistant runtime policy engine should treat a query as dasher data if 1) this bit is true in the string redaction, and 2) the user has a linked dasher account, and apply a more restrictive rule for whitelisting, regardless of the actual account provenance in Sensitivity. Example: [User logged in to their personal gmail account.] Q1: "Schedule a meeting tiltled okr review at 3pm". Assistant: "Should I scheduled it on your xyz@gmail.com account?" Q2: "No, add it to my xyz@bigcorp.com account." We don't know Q1 is dasher data until Q2. To prevent leaking of Q1 to non-dasher approved binaries, this bit should be used as a proactive measure. It might introduce some over-triggering (e.g., user says "Yes" in Q2), but is much better than blindly treating every query as dasher, not considering whether it actually triggers any multi-account capable intents or not (see b/164420114 for example).
    """

    previous_query: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersSensitivityInstructionPreviousQuery],
        FieldMetadata(alias="previousQuery"),
        pydantic.Field(alias="previousQuery"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
