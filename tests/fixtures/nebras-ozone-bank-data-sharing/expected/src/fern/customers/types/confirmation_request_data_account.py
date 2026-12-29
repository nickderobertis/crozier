

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .confirmation_request_data_account_name import ConfirmationRequestDataAccountName
from .confirmation_request_data_account_scheme_name import ConfirmationRequestDataAccountSchemeName


class ConfirmationRequestDataAccount(UniversalBaseModel):
    """
    Account for which confirmation of payee details is required.
    """

    scheme_name: typing_extensions.Annotated[
        ConfirmationRequestDataAccountSchemeName,
        FieldMetadata(alias="schemeName"),
        pydantic.Field(
            alias="schemeName",
            description="Name of the identification scheme for the account. Encoded with allowable values published in an external list.",
        ),
    ]
    """
    Name of the identification scheme for the account. Encoded with allowable values published in an external list.
    """

    identification: str = pydantic.Field()
    """
    Identification for the account assigned by the LFI based on the Account Scheme Name. This identification is known by the User account owner. For IBAN, refer to the ISO Standard 13616.
    """

    name: ConfirmationRequestDataAccountName

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
