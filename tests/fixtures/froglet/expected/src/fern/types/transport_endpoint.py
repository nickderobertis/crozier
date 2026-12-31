

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TransportEndpoint(UniversalBaseModel):
    """
    A reachable network endpoint for this provider.
    """

    transport: str
    uri: str
    created_at: typing.Optional[int] = None
    expires_at: typing.Optional[int] = None
    priority: int = pydantic.Field()
    """
    Lower value means higher preference.
    """

    features: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
