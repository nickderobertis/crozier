

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HostEntry(UniversalBaseModel):
    """
    Host table entry
    """

    address: str = pydantic.Field()
    """
    Ipv4 or ipv6 address
    """

    hostname: str = pydantic.Field()
    """
    Host names may contain only alphanumeric characters, minus signs ('-'), and periods ('.'). They must begin with an alphabetic character and end with an alphanumeric character.
    """

    aliases: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional aliases provide for name changes, alternate spellings, shorter hostnames, or generic hostnames (for example, localhost)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
