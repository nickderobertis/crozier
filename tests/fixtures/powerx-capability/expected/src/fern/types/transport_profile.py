

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transport_kind import TransportKind
from .transport_profile_mode import TransportProfileMode
from .transport_profile_retry import TransportProfileRetry


class TransportProfile(UniversalBaseModel):
    transport: TransportKind
    mode: TransportProfileMode
    timeout_ms: int
    retry: TransportProfileRetry
    streaming: typing.Optional[bool] = None
    qos: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
