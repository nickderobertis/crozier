

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .country_code import CountryCode
from .email_address import EmailAddress
from .name import Name
from .phone import Phone


class PayerInfo(UniversalBaseModel):
    """
    The payer information.
    """

    account_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal` customer account ID.
    """

    email_address: typing.Optional[EmailAddress] = pydantic.Field(default=None)
    """
    The email address of the payer.
    """

    phone_number: typing.Optional[Phone] = pydantic.Field(default=None)
    """
    The primary phone number of the payer.
    """

    address_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The address status of the payer. Value is either:<ul><li><code>Y</code>. Verified.</li><li><code>N</code>. Not verified.</li></ul>
    """

    payer_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The status of the payer. Value is `Y` or `N`.
    """

    payer_name: typing.Optional[Name] = pydantic.Field(default=None)
    """
    The payer name.
    """

    country_code: typing.Optional[CountryCode] = pydantic.Field(default=None)
    """
    The [two-character ISO 3166-1 code](/api/rest/reference/country-codes/) that identifies the country or region of the payer.<blockquote><strong>Note:</strong> The country code for Great Britain is <code>GB</code> and not <code>UK</code> as used in the top-level domain names for that country. Use the `C2` country code for China worldwide for comparable uncontrolled price (CUP) method, bank card, and cross-border transactions.</blockquote>
    """

    address: typing.Optional[Address] = pydantic.Field(default=None)
    """
    The payer address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
