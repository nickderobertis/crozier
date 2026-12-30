

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_sensitivity_argument_eval_policy import KnowledgeAnswersSensitivityArgumentEvalPolicy


class KnowledgeAnswersSensitivityIntentEvalPolicy(UniversalBaseModel):
    """
    Policy controlling intent level eval.
    """

    all_arguments: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersSensitivityArgumentEvalPolicy],
        FieldMetadata(alias="allArguments"),
        pydantic.Field(
            alias="allArguments", description="Policy for all arguments, so no need to repeat on every argument."
        ),
    ] = None
    """
    Policy for all arguments, so no need to repeat on every argument.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Controls whether to enabled limited logging (rpc whitelisting + GWS log query redaction) if the intent wins post-fulfillment ranking.
    """

    nested_intent_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nestedIntentOnly"),
        pydantic.Field(
            alias="nestedIntentOnly",
            description="The eval policy won't apply if the annotated intent is a root. This check is majorly to prevent calling IntentScrubber halfway from InterpretationScrubber via nested intents.",
        ),
    ] = None
    """
    The eval policy won't apply if the annotated intent is a root. This check is majorly to prevent calling IntentScrubber halfway from InterpretationScrubber via nested intents.
    """

    scrub_entire_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="scrubEntireIntent"),
        pydantic.Field(
            alias="scrubEntireIntent",
            description="Scrub entire intent before saving to eval storage, leaving only intent name and sensitivity info.",
        ),
    ] = None
    """
    Scrub entire intent before saving to eval storage, leaving only intent name and sensitivity info.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
