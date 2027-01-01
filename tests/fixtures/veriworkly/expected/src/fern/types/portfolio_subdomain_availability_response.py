

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .portfolio_subdomain_availability_response_data import PortfolioSubdomainAvailabilityResponseData


class PortfolioSubdomainAvailabilityResponse(UniversalBaseModel):
    success: bool
    message: str
    data: PortfolioSubdomainAvailabilityResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
