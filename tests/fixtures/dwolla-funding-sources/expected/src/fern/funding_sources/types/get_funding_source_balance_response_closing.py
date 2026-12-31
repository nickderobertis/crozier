

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_funding_source_balance_response_closing_available import GetFundingSourceBalanceResponseClosingAvailable
from .get_funding_source_balance_response_closing_closing import GetFundingSourceBalanceResponseClosingClosing
from .get_funding_source_balance_response_closing_links import GetFundingSourceBalanceResponseClosingLinks


class GetFundingSourceBalanceResponseClosing(UniversalBaseModel):
    """
    Response for retrieving balance of a bank account verified through Open Banking
    """

    links: typing_extensions.Annotated[
        GetFundingSourceBalanceResponseClosingLinks, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ]
    available: GetFundingSourceBalanceResponseClosingAvailable
    closing: GetFundingSourceBalanceResponseClosingClosing
    last_updated: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastUpdated"), pydantic.Field(alias="lastUpdated")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
