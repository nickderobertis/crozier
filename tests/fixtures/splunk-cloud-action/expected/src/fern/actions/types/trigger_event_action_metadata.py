

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TriggerEventActionMetadata(UniversalBaseModel):
    addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of email addresses to include as recipients. Requires a special permission set for use. Please DO NOT include actual bouncing emails in automated testing.
    """

    members: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of tenant member names, whose profile email addresses will be included as recipients.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
