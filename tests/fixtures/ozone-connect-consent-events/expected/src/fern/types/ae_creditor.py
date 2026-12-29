

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_confirmation_of_payee_response import AeConfirmationOfPayeeResponse
from .ae_creditor_creditor import AeCreditorCreditor
from .ae_creditor_creditor_account import AeCreditorCreditorAccount
from .ae_creditor_creditor_agent import AeCreditorCreditorAgent


class AeCreditor(UniversalBaseModel):
    """
    Identification elements for a Creditor.
    """

    creditor_agent: typing_extensions.Annotated[
        typing.Optional[AeCreditorCreditorAgent],
        FieldMetadata(alias="CreditorAgent"),
        pydantic.Field(alias="CreditorAgent", description="Refers to the Financial Institution."),
    ] = None
    """
    Refers to the Financial Institution.
    """

    creditor: typing_extensions.Annotated[
        typing.Optional[AeCreditorCreditor],
        FieldMetadata(alias="Creditor"),
        pydantic.Field(alias="Creditor", description="Party to which an amount of money is due."),
    ] = None
    """
    Party to which an amount of money is due.
    """

    creditor_account: typing_extensions.Annotated[
        typing.Optional[AeCreditorCreditorAccount],
        FieldMetadata(alias="CreditorAccount"),
        pydantic.Field(
            alias="CreditorAccount",
            description="Unambiguous identification of the account of the creditor to which a credit entry will be posted.",
        ),
    ] = None
    """
    Unambiguous identification of the account of the creditor to which a credit entry will be posted.
    """

    confirmation_of_payee_response: typing_extensions.Annotated[
        typing.Optional[AeConfirmationOfPayeeResponse],
        FieldMetadata(alias="ConfirmationOfPayeeResponse"),
        pydantic.Field(alias="ConfirmationOfPayeeResponse"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
