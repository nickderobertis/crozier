

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProprietaryBankTransactionCode(UniversalBaseModel):
    """
    ProprietaryBankTransactionCode is mandatory when the BankTransactionCode (with code specifying the Domain, Family and SubFamily as per External Codes ISO20022) is absent.
    Set of elements to fully identify a proprietary bank transaction code
    """

    code: str = pydantic.Field()
    """
    Proprietary bank transaction code to identify the underlying transaction.
    """

    issuer: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identification of the issuer of the proprietary bank transaction code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
