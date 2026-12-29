

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_job_failure_conditions import LlamaParseJobFailureConditions
from .llama_parse_timeouts import LlamaParseTimeouts


class LlamaParseProcessingControl(UniversalBaseModel):
    timeouts: typing.Optional[LlamaParseTimeouts] = pydantic.Field(default=None)
    """
    Timeout configuration for parsing jobs
    """

    job_failure_conditions: typing.Optional[LlamaParseJobFailureConditions] = pydantic.Field(default=None)
    """
    Conditions that determine job failure
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
