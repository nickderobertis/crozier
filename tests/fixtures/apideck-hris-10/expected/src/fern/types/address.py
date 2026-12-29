

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address_type import AddressType
from .row_version import RowVersion


class Address(UniversalBaseModel):
    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of city.
    """

    contact_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the contact person at the address
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    country code according to ISO 3166-1 alpha-2.
    """

    county: typing.Optional[str] = pydantic.Field(default=None)
    """
    Address field that holds a sublocality, such as a county
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address of the address
    """

    fax: typing.Optional[str] = pydantic.Field(default=None)
    """
    Fax number of the address
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the address.
    """

    latitude: typing.Optional[str] = pydantic.Field(default=None)
    """
    Latitude of the address
    """

    line1: typing.Optional[str] = pydantic.Field(default=None)
    """
    Line 1 of the address e.g. number, street, suite, apt #, etc.
    """

    line2: typing.Optional[str] = pydantic.Field(default=None)
    """
    Line 2 of the address
    """

    line3: typing.Optional[str] = pydantic.Field(default=None)
    """
    Line 3 of the address
    """

    line4: typing.Optional[str] = pydantic.Field(default=None)
    """
    Line 4 of the address
    """

    longitude: typing.Optional[str] = pydantic.Field(default=None)
    """
    Longitude of the address
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the address.
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional notes
    """

    phone_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Phone number of the address
    """

    postal_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Zip code or equivalent.
    """

    row_version: typing.Optional[RowVersion] = None
    salutation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Salutation of the contact person at the address
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of state
    """

    street_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Street number
    """

    string: typing.Optional[str] = pydantic.Field(default=None)
    """
    The address string. Some APIs don't provide structured address data.
    """

    type: typing.Optional[AddressType] = pydantic.Field(default=None)
    """
    The type of address.
    """

    website: typing.Optional[str] = pydantic.Field(default=None)
    """
    Website of the address
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
