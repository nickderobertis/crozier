

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_funding_source_balance_response_links_available import GetFundingSourceBalanceResponseLinksAvailable
from .get_funding_source_balance_response_links_links import GetFundingSourceBalanceResponseLinksLinks


class GetFundingSourceBalanceResponseLinks(UniversalBaseModel):
    """
    Response for retrieving balance of a settlement account with bankUsageType = card-network
    """

    links: typing_extensions.Annotated[
        GetFundingSourceBalanceResponseLinksLinks, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ]
    available: GetFundingSourceBalanceResponseLinksAvailable

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
