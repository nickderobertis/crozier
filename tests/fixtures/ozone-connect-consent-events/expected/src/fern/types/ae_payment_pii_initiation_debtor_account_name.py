

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AePaymentPiiInitiationDebtorAccountName(UniversalBaseModel):
    """
    The Account Holder Name is the name or names of the Account owner(s) represented at the account level
    """

    en: typing.Optional[str] = pydantic.Field(default=None)
    """
    English value of the string
    """

    ar: typing.Optional[str] = pydantic.Field(default=None)
    """
    Arabic value of the string
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
