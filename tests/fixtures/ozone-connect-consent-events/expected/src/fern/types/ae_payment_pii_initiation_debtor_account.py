

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_payment_pii_initiation_debtor_account_name import AePaymentPiiInitiationDebtorAccountName
from .ae_payment_pii_initiation_debtor_account_scheme_name import AePaymentPiiInitiationDebtorAccountSchemeName


class AePaymentPiiInitiationDebtorAccount(UniversalBaseModel):
    """
    Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction.
    """

    scheme_name: typing_extensions.Annotated[
        AePaymentPiiInitiationDebtorAccountSchemeName,
        FieldMetadata(alias="SchemeName"),
        pydantic.Field(
            alias="SchemeName",
            description="Name of the identification scheme, in a coded form as published in an external list.",
        ),
    ]
    """
    Name of the identification scheme, in a coded form as published in an external list.
    """

    identification: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Identification"),
        pydantic.Field(
            alias="Identification",
            description="Identification for the account assigned by the LFI based on the Account Scheme Name.\nThis identification is known by the User account owner.",
        ),
    ]
    """
    Identification for the account assigned by the LFI based on the Account Scheme Name.
    This identification is known by the User account owner.
    """

    name: typing_extensions.Annotated[
        typing.Optional[AePaymentPiiInitiationDebtorAccountName],
        FieldMetadata(alias="Name"),
        pydantic.Field(
            alias="Name",
            description="The Account Holder Name is the name or names of the Account owner(s) represented at the account level",
        ),
    ] = None
    """
    The Account Holder Name is the name or names of the Account owner(s) represented at the account level
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
