

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CalculatePerformanceResponse(UniversalBaseModel):
    portfolio_id: str = pydantic.Field()
    """
    Portfolio ID
    """

    start_date: dt.date = pydantic.Field()
    """
    Start date
    """

    end_date: dt.date = pydantic.Field()
    """
    End date
    """

    twr: float = pydantic.Field()
    """
    Time-weighted return
    """

    mwr: float = pydantic.Field()
    """
    Money-weighted return
    """

    volatility: typing.Optional[float] = pydantic.Field(default=None)
    """
    Volatility
    """

    sharpe_ratio: typing.Optional[float] = pydantic.Field(default=None)
    """
    Sharpe ratio
    """

    max_drawdown: typing.Optional[float] = pydantic.Field(default=None)
    """
    Maximum drawdown
    """

    benchmark_return: typing.Optional[float] = pydantic.Field(default=None)
    """
    Benchmark return
    """

    benchmark_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Benchmark ID
    """

    calculated_at: dt.datetime = pydantic.Field()
    """
    Calculation timestamp
    """

    details: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Performance details
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
