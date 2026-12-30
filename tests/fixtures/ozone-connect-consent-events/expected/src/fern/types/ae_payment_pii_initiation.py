

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_creditor import AeCreditor
from .ae_payment_pii_initiation_debtor_account import AePaymentPiiInitiationDebtorAccount


class AePaymentPiiInitiation(UniversalBaseModel):
    """
    The Initiation payload is sent by the initiating party to the LFI. It is used to request movement of funds from the debtor account to a creditor.
    """

    debtor_account: typing_extensions.Annotated[
        typing.Optional[AePaymentPiiInitiationDebtorAccount],
        FieldMetadata(alias="DebtorAccount"),
        pydantic.Field(
            alias="DebtorAccount",
            description="Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction.",
        ),
    ] = None
    """
    Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction.
    """

    creditor: typing_extensions.Annotated[
        typing.Optional[typing.List[AeCreditor]],
        FieldMetadata(alias="Creditor"),
        pydantic.Field(
            alias="Creditor", description="(Array) Identification elements for a Creditor associated with the consent"
        ),
    ] = None
    """
    (Array) Identification elements for a Creditor associated with the consent
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
