

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .country_code import CountryCode
from .transfer_method_list import TransferMethodList


class CountryTransferMethodCurrencySelection(UniversalBaseModel):
    """
    Requested country, transfer method and currency.
    """

    country: typing.Optional[CountryCode] = pydantic.Field(default=None)
    """
    Country.
    """

    transfer_methods: typing.Optional[TransferMethodList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
