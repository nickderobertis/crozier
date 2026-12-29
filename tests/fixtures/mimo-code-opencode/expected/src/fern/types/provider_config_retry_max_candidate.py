

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider_config_retry_max_candidate_mode import ProviderConfigRetryMaxCandidateMode


class ProviderConfigRetryMaxCandidate(UniversalBaseModel):
    mode: typing.Optional[ProviderConfigRetryMaxCandidateMode] = pydantic.Field(default=None)
    """
    bounded stops after maxRetries; persistent ignores the retry count and waits until cancellation or deadline
    """

    max_retries: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxRetries"),
        pydantic.Field(
            alias="maxRetries",
            description="Retries after the initial attempt; 0 disables retries and the maximum is 100",
        ),
    ] = None
    """
    Retries after the initial attempt; 0 disables retries and the maximum is 100
    """

    deadline_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deadlineMs"),
        pydantic.Field(
            alias="deadlineMs",
            description="Wall-clock retry deadline in milliseconds; use noDeadline for an explicit unlimited deadline",
        ),
    ] = None
    """
    Wall-clock retry deadline in milliseconds; use noDeadline for an explicit unlimited deadline
    """

    no_deadline: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="noDeadline"),
        pydantic.Field(
            alias="noDeadline",
            description="Disable the wall-clock retry deadline explicitly; maxRetries still applies to bounded budgets",
        ),
    ] = None
    """
    Disable the wall-clock retry deadline explicitly; maxRetries still applies to bounded budgets
    """

    initial_delay_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="initialDelayMs"), pydantic.Field(alias="initialDelayMs")
    ] = None
    max_delay_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxDelayMs"), pydantic.Field(alias="maxDelayMs")
    ] = None
    jitter_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="jitterRatio"), pydantic.Field(alias="jitterRatio")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
