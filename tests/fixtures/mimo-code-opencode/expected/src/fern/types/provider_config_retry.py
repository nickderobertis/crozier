

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider_config_retry_max_candidate import ProviderConfigRetryMaxCandidate
from .provider_config_retry_max_judge import ProviderConfigRetryMaxJudge
from .provider_config_retry_network import ProviderConfigRetryNetwork
from .provider_config_retry_rate_limit import ProviderConfigRetryRateLimit
from .provider_config_retry_request import ProviderConfigRetryRequest
from .provider_config_retry_server import ProviderConfigRetryServer
from .provider_config_retry_stream import ProviderConfigRetryStream
from .provider_config_retry_unknown import ProviderConfigRetryUnknown


class ProviderConfigRetry(UniversalBaseModel):
    """
    Provider-specific overrides for retry budgets
    """

    request: typing.Optional[ProviderConfigRetryRequest] = None
    stream: typing.Optional[ProviderConfigRetryStream] = None
    max_candidate: typing_extensions.Annotated[
        typing.Optional[ProviderConfigRetryMaxCandidate],
        FieldMetadata(alias="maxCandidate"),
        pydantic.Field(alias="maxCandidate"),
    ] = None
    max_judge: typing_extensions.Annotated[
        typing.Optional[ProviderConfigRetryMaxJudge], FieldMetadata(alias="maxJudge"), pydantic.Field(alias="maxJudge")
    ] = None
    network: typing.Optional[ProviderConfigRetryNetwork] = None
    server: typing.Optional[ProviderConfigRetryServer] = None
    rate_limit: typing_extensions.Annotated[
        typing.Optional[ProviderConfigRetryRateLimit],
        FieldMetadata(alias="rateLimit"),
        pydantic.Field(alias="rateLimit"),
    ] = None
    unknown: typing.Optional[ProviderConfigRetryUnknown] = None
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
