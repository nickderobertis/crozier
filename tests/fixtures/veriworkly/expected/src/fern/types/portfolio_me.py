

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .portfolio_draft import PortfolioDraft
from .portfolio_me_publication import PortfolioMePublication


class PortfolioMe(UniversalBaseModel):
    draft: typing.Optional[PortfolioDraft] = pydantic.Field(default=None)
    """
    Null when the caller has never saved a portfolio draft.
    """

    publication: typing.Optional[PortfolioMePublication] = None
    billing: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Same shape as the Billing "/billing/me" response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
