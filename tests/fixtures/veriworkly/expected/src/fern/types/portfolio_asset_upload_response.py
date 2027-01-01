

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .portfolio_asset_upload_response_data import PortfolioAssetUploadResponseData


class PortfolioAssetUploadResponse(UniversalBaseModel):
    success: bool
    message: str
    data: PortfolioAssetUploadResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
