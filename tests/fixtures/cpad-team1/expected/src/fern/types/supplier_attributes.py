

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SupplierAttributes(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Supplier's name
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Supplier's email address
    """

    phone_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Supplier's phone number
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Supplier's country
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    Supplier's country region/state
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Supplier's address
    """

    balance: typing.Optional[int] = pydantic.Field(default=None)
    """
    Supplier's balance in USD dollar
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Supplier's account creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Supplier's account last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
