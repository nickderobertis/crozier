

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RelayTransportActivationRequest(UniversalBaseModel):
    service_id: str
    revision_hash: str
    activation_token: str
    public_url: str
    relay_control_url: str = pydantic.Field()
    """
    Exact configured relay control endpoint approved by the caller; non-TLS WS is accepted only for literal loopback development endpoints.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
