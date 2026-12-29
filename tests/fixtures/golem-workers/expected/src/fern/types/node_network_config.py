

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NodeNetworkConfig(UniversalBaseModel):
    ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    Ip of the node in the network. If `None`, next free ip will be assigned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
