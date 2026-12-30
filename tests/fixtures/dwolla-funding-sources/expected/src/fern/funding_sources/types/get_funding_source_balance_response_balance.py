

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.hal_link import HalLink
from .get_funding_source_balance_response_balance_balance import GetFundingSourceBalanceResponseBalanceBalance
from .get_funding_source_balance_response_balance_total import GetFundingSourceBalanceResponseBalanceTotal


class GetFundingSourceBalanceResponseBalance(UniversalBaseModel):
    """
    Response for retrieving balance of a Dwolla Balance funding source
    """

    links: typing_extensions.Annotated[
        typing.Dict[str, HalLink], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ]
    balance: GetFundingSourceBalanceResponseBalanceBalance
    total: GetFundingSourceBalanceResponseBalanceTotal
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
