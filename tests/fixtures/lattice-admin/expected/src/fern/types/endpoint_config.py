

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EndpointConfig(UniversalBaseModel):
    address: str = pydantic.Field()
    """
    Endpoint IP address or hostname
    """

    port: int = pydantic.Field()
    """
    Endpoint port
    """

    weight: typing.Optional[int] = pydantic.Field(default=None)
    """
    Endpoint weight for load balancing
    """

    metadata: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Endpoint metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
