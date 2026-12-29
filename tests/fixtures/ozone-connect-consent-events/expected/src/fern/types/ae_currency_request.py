

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_charge_bearer_type1code import AeChargeBearerType1Code
from .ae_currency_request_exchange_rate_information import AeCurrencyRequestExchangeRateInformation
from .ae_currency_request_instruction_priority import AeCurrencyRequestInstructionPriority


class AeCurrencyRequest(UniversalBaseModel):
    """
    The details of the non-local currency or FX request that has been agreed between the User and the TPP.

    The LFI may return different ChargeBearer and ExchangeRateInformation in the Consent object.
    """

    instruction_priority: typing_extensions.Annotated[
        typing.Optional[AeCurrencyRequestInstructionPriority],
        FieldMetadata(alias="InstructionPriority"),
        pydantic.Field(
            alias="InstructionPriority",
            description="Indicator of the urgency or order of importance that the instructing party would like the instructed party to apply to the processing of the instruction.",
        ),
    ] = None
    """
    Indicator of the urgency or order of importance that the instructing party would like the instructed party to apply to the processing of the instruction.
    """

    extended_purpose: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ExtendedPurpose"),
        pydantic.Field(alias="ExtendedPurpose", description="Specifies the purpose of an international payment."),
    ] = None
    """
    Specifies the purpose of an international payment.
    """

    charge_bearer: typing_extensions.Annotated[
        typing.Optional[AeChargeBearerType1Code],
        FieldMetadata(alias="ChargeBearer"),
        pydantic.Field(alias="ChargeBearer"),
    ] = None
    currency_of_transfer: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="CurrencyOfTransfer"),
        pydantic.Field(
            alias="CurrencyOfTransfer",
            description="Specifies the currency of the to be transferred amount, which is different from the currency of the debtor's account.",
        ),
    ]
    """
    Specifies the currency of the to be transferred amount, which is different from the currency of the debtor's account.
    """

    destination_country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DestinationCountryCode"),
        pydantic.Field(
            alias="DestinationCountryCode",
            description="Country in which Credit Account is domiciled. Code to identify a country, a dependency, or another area of particular geopolitical interest, on the basis of country names obtained from the United Nations (ISO 3166, Alpha-2 code).",
        ),
    ] = None
    """
    Country in which Credit Account is domiciled. Code to identify a country, a dependency, or another area of particular geopolitical interest, on the basis of country names obtained from the United Nations (ISO 3166, Alpha-2 code).
    """

    exchange_rate_information: typing_extensions.Annotated[
        typing.Optional[AeCurrencyRequestExchangeRateInformation],
        FieldMetadata(alias="ExchangeRateInformation"),
        pydantic.Field(
            alias="ExchangeRateInformation", description="Provides details on the currency exchange rate and contract."
        ),
    ] = None
    """
    Provides details on the currency exchange rate and contract.
    """

    fx_quote_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="FxQuoteId"),
        pydantic.Field(
            alias="FxQuoteId",
            description="Required where the consent or payment initiation request relates to a previously quoted FX trade. The TPP must provide the `QuoteId` value where a long-lived consent exists, meaning that each payment initiation request will relate to a different `QuoteId` value.",
        ),
    ] = None
    """
    Required where the consent or payment initiation request relates to a previously quoted FX trade. The TPP must provide the `QuoteId` value where a long-lived consent exists, meaning that each payment initiation request will relate to a different `QuoteId` value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
