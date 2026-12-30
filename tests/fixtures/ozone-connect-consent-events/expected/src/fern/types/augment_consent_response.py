

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_charges import AeCharges
from .ae_exchange_rate_information import AeExchangeRateInformation
from .ae_open_finance_billing import AeOpenFinanceBilling


class AugmentConsentResponse(UniversalBaseModel):
    """
    Fields to be added to the consent
    """

    charges: typing_extensions.Annotated[
        typing.Optional[AeCharges], FieldMetadata(alias="Charges"), pydantic.Field(alias="Charges")
    ] = None
    exchange_rate: typing_extensions.Annotated[
        typing.Optional[AeExchangeRateInformation],
        FieldMetadata(alias="ExchangeRate"),
        pydantic.Field(alias="ExchangeRate"),
    ] = None
    open_finance_billing: typing_extensions.Annotated[
        typing.Optional[AeOpenFinanceBilling],
        FieldMetadata(alias="OpenFinanceBilling"),
        pydantic.Field(alias="OpenFinanceBilling"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
