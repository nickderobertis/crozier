

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HttpForward(UniversalBaseModel):
    host: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subdomain this forward applies to, without the domain part.
    
    For instance, `www` in the context of the `example.com` domain signifies a forward for `www.example.com`.
    """

    frame: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to enable frame forwarding using an iframe embed. **NOT** recommended for a variety of reasons.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to forward to. Must include scheme, e.g. `https://` or `ftp://`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
