

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersSensitivityStoragePolicy(UniversalBaseModel):
    """
    Policies controlling the storage.
    """

    encrypt_argument_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="encryptArgumentValue"),
        pydantic.Field(
            alias="encryptArgumentValue",
            description="The contents of the argument value should be encrypted before being written to a persistent storage (even if the storage has short time-to-live). No-op when specified at intent level.",
        ),
    ] = None
    """
    The contents of the argument value should be encrypted before being written to a persistent storage (even if the storage has short time-to-live). No-op when specified at intent level.
    """

    encrypt_field_candidate_value_term: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="encryptFieldCandidateValueTerm"),
        pydantic.Field(
            alias="encryptFieldCandidateValueTerm",
            description="If true, triggers encryption of |value_term| [1] and move into |sensitive_value_term|. This is useful to support finer grain encryption controls for disambiguation, where the broader |encrypt_argument_value| is too restrictive. In particular, when we know that the values being disambiguated are non-sensitive (e.g. opaque event IDs), but the value_terms are sensitive (e.g. event titles), it can be helpful for debugging purposes to circulate the value unencrypted. This policy only has an effect when configured at argument-level. It has no effect in Intent or PreviousQuery stanzas. See go/delete-event-disambiguation-redaction-v2 for context and usage. [1]cs/s:quality.dialog_manager.IntentStateSignals.FieldCandidate.value_term",
        ),
    ] = None
    """
    If true, triggers encryption of |value_term| [1] and move into |sensitive_value_term|. This is useful to support finer grain encryption controls for disambiguation, where the broader |encrypt_argument_value| is too restrictive. In particular, when we know that the values being disambiguated are non-sensitive (e.g. opaque event IDs), but the value_terms are sensitive (e.g. event titles), it can be helpful for debugging purposes to circulate the value unencrypted. This policy only has an effect when configured at argument-level. It has no effect in Intent or PreviousQuery stanzas. See go/delete-event-disambiguation-redaction-v2 for context and usage. [1]cs/s:quality.dialog_manager.IntentStateSignals.FieldCandidate.value_term
    """

    encrypt_query_annotation_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="encryptQueryAnnotationData"),
        pydantic.Field(
            alias="encryptQueryAnnotationData",
            description="If this is set true, we encrypt QueryAnnotationDataProto prior to writing it to Footprint ASSISTANT_EPHEMERAL corpus. This enables restricting ACL to the data.",
        ),
    ] = None
    """
    If this is set true, we encrypt QueryAnnotationDataProto prior to writing it to Footprint ASSISTANT_EPHEMERAL corpus. This enables restricting ACL to the data.
    """

    scrub_auxiliary_fields_in_conversation_snapshot: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="scrubAuxiliaryFieldsInConversationSnapshot"),
        pydantic.Field(
            alias="scrubAuxiliaryFieldsInConversationSnapshot",
            description="If this is set to true, the following fields in ConversationSnapshot are scrubbed: * circulated_state.squery * spoken_query * All client_op arguments |from_assistant| interactions",
        ),
    ] = None
    """
    If this is set to true, the following fields in ConversationSnapshot are scrubbed: * circulated_state.squery * spoken_query * All client_op arguments |from_assistant| interactions
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
