

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .email_address import EmailAddress
from .email_type import EmailType


class Email(UniversalBaseModel):
    """
    An email address at which the person or business can be contacted.
    """

    type: EmailType = pydantic.Field()
    """
    The role of the email address.
    """

    email: EmailAddress

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
