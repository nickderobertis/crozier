

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency_code_list import CurrencyCodeList
from .transfer_method_transfer_method_type import TransferMethodTransferMethodType


class TransferMethod(UniversalBaseModel):
    """
    Requested transfer method and currency for a country.
    """

    transfer_method_type: typing.Optional[TransferMethodTransferMethodType] = pydantic.Field(default=None)
    """
    Transfer Method type.
    """

    currencies: typing.Optional[CurrencyCodeList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
