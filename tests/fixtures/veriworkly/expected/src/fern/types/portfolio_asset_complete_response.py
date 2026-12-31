

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .portfolio_asset_complete_response_data import PortfolioAssetCompleteResponseData


class PortfolioAssetCompleteResponse(UniversalBaseModel):
    success: bool
    message: str
    data: PortfolioAssetCompleteResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
