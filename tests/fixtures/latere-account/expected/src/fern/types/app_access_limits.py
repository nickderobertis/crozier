

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppAccessLimits(UniversalBaseModel):
    max_emails_per_invite: int = pydantic.Field()
    """
    The most addresses one invite names.
    """

    max_password: int = pydantic.Field()
    """
    The most characters a password has.
    """

    max_people: int = pydantic.Field()
    """
    The most people with access to one app, pending invites included.
    """

    min_password: int = pydantic.Field()
    """
    The fewest characters a password has.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
