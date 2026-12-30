

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .portfolio_status import PortfolioStatus


class Portfolio(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the portfolio
    """

    tenant_id: str = pydantic.Field()
    """
    Tenant ID that owns this portfolio
    """

    name: str = pydantic.Field()
    """
    Portfolio name
    """

    client_id: str = pydantic.Field()
    """
    Client ID that owns this portfolio
    """

    inception_date: dt.date = pydantic.Field()
    """
    Portfolio inception date
    """

    benchmark_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Portfolio benchmark ID
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Portfolio creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Portfolio last updated timestamp
    """

    status: PortfolioStatus = pydantic.Field()
    """
    Portfolio status
    """

    metadata: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Additional portfolio metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
