

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_creditor_creditor_account_type import AeCreditorCreditorAccountType
from .ae_creditor_external_account_identification_code import AeCreditorExternalAccountIdentificationCode
from .ae_identification import AeIdentification
from .ae_name import AeName
from .ae_trading_name import AeTradingName


class AeCreditorCreditorAccount(UniversalBaseModel):
    """
    Unambiguous identification of the account of the creditor to which a credit entry will be posted.
    """

    scheme_name: typing_extensions.Annotated[
        AeCreditorExternalAccountIdentificationCode,
        FieldMetadata(alias="SchemeName"),
        pydantic.Field(alias="SchemeName"),
    ]
    identification: typing_extensions.Annotated[
        AeIdentification, FieldMetadata(alias="Identification"), pydantic.Field(alias="Identification")
    ]
    name: typing_extensions.Annotated[AeName, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    trading_name: typing_extensions.Annotated[
        typing.Optional[AeTradingName], FieldMetadata(alias="TradingName"), pydantic.Field(alias="TradingName")
    ] = None
    type: typing_extensions.Annotated[
        AeCreditorCreditorAccountType,
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="The Creditor (Payee) Type, based on an allowed list."),
    ]
    """
    The Creditor (Payee) Type, based on an allowed list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
