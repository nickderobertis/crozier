

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IpipTrunkSpec(UniversalBaseModel):
    peer_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Static peer SIP URI for IP-IP peering. Reserved; not yet implemented.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
