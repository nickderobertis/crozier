

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .knowledge_answers_sensitivity_argument_eval_policy import KnowledgeAnswersSensitivityArgumentEvalPolicy
from .knowledge_answers_sensitivity_logging_policy import KnowledgeAnswersSensitivityLoggingPolicy
from .knowledge_answers_sensitivity_serving_policy import KnowledgeAnswersSensitivityServingPolicy
from .knowledge_answers_sensitivity_storage_policy import KnowledgeAnswersSensitivityStoragePolicy


class KnowledgeAnswersSensitivityInstructionArgument(UniversalBaseModel):
    """
    Slot/Argument level instructions.
    """

    eval: typing.Optional[KnowledgeAnswersSensitivityArgumentEvalPolicy] = None
    logging: typing.Optional[KnowledgeAnswersSensitivityLoggingPolicy] = None
    serving: typing.Optional[KnowledgeAnswersSensitivityServingPolicy] = None
    storage: typing.Optional[KnowledgeAnswersSensitivityStoragePolicy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
