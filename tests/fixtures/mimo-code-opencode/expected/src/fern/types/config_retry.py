

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_retry_max_candidate import ConfigRetryMaxCandidate
from .config_retry_max_judge import ConfigRetryMaxJudge
from .config_retry_network import ConfigRetryNetwork
from .config_retry_rate_limit import ConfigRetryRateLimit
from .config_retry_request import ConfigRetryRequest
from .config_retry_server import ConfigRetryServer
from .config_retry_stream import ConfigRetryStream
from .config_retry_unknown import ConfigRetryUnknown


class ConfigRetry(UniversalBaseModel):
    """
    Retry budgets for provider requests, streams, and long-running network recovery
    """

    request: typing.Optional[ConfigRetryRequest] = None
    stream: typing.Optional[ConfigRetryStream] = None
    max_candidate: typing_extensions.Annotated[
        typing.Optional[ConfigRetryMaxCandidate],
        FieldMetadata(alias="maxCandidate"),
        pydantic.Field(alias="maxCandidate"),
    ] = None
    max_judge: typing_extensions.Annotated[
        typing.Optional[ConfigRetryMaxJudge], FieldMetadata(alias="maxJudge"), pydantic.Field(alias="maxJudge")
    ] = None
    network: typing.Optional[ConfigRetryNetwork] = None
    server: typing.Optional[ConfigRetryServer] = None
    rate_limit: typing_extensions.Annotated[
        typing.Optional[ConfigRetryRateLimit], FieldMetadata(alias="rateLimit"), pydantic.Field(alias="rateLimit")
    ] = None
    unknown: typing.Optional[ConfigRetryUnknown] = None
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
