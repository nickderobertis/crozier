

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bank_account import BankAccount


class BankAccountList(UniversalBaseModel):
    """
    A object with a data property that contains an array of up to limit bank accounts. Each entry in the array is a separate bank account object. If no more bank accounts are available, the resulting array will be empty.
    """

    data: typing.Optional[typing.List[BankAccount]] = None
    total: typing.Optional[int] = None
    per_page: typing.Optional[int] = None
    current_page: typing.Optional[int] = None
    last_page: typing.Optional[int] = None
    prev_page_url: typing.Optional[str] = None
    next_page_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
