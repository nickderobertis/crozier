

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .email_address import EmailAddress


class CommunicationDetails(UniversalBaseModel):
    """
    The contact details that a merchant provides to the customer to use to share their evidence documents.
    """

    email: typing.Optional[EmailAddress] = pydantic.Field(default=None)
    """
    The email address that is provided by the merchant where the customer can share the evidences.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    The merchant provided notes that are visible to both the customer and PayPal.
    """

    time_posted: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the contact details were posted, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
