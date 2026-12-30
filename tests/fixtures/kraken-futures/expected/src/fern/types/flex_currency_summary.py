

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .currencies import Currencies
from .flex_currency_summary_type import FlexCurrencySummaryType


class FlexCurrencySummary(UniversalBaseModel):
    type: typing.Optional[FlexCurrencySummaryType] = pydantic.Field(default=None)
    """
    The type of the account (always multiCollateralMarginAccount).
    """

    currencies: typing.Optional[typing.Dict[str, Currencies]] = pydantic.Field(default=None)
    """
    Structure with collateral currency details.
    """

    available_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="availableMargin"),
        pydantic.Field(alias="availableMargin", description="Margin available for trading."),
    ] = None
    """
    Margin available for trading.
    """

    initial_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="initialMargin"),
        pydantic.Field(alias="initialMargin", description="Total initial margin held for open positions (USD)."),
    ] = None
    """
    Total initial margin held for open positions (USD).
    """

    initial_margin_with_orders: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="initialMarginWithOrders"),
        pydantic.Field(
            alias="initialMarginWithOrders",
            description="Total initial margin held for open positions and open orders (USD).",
        ),
    ] = None
    """
    Total initial margin held for open positions and open orders (USD).
    """

    maintenance_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maintenanceMargin"),
        pydantic.Field(
            alias="maintenanceMargin", description="Total maintenance margin held for open positions (USD)."
        ),
    ] = None
    """
    Total maintenance margin held for open positions (USD).
    """

    balance_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="balanceValue"),
        pydantic.Field(alias="balanceValue", description="USD value of all collateral in multi-collateral wallet."),
    ] = None
    """
    USD value of all collateral in multi-collateral wallet.
    """

    portfolio_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="portfolioValue"),
        pydantic.Field(alias="portfolioValue", description="Balance value plus unrealised PnL in USD."),
    ] = None
    """
    Balance value plus unrealised PnL in USD.
    """

    collateral_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="collateralValue"),
        pydantic.Field(alias="collateralValue", description="USD value of balances in account usable for margin."),
    ] = None
    """
    USD value of balances in account usable for margin.
    """

    pnl: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unrealised PnL in USD.
    """

    unrealized_funding: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unrealizedFunding"),
        pydantic.Field(alias="unrealizedFunding", description="Unrealised funding from funding rate (USD)."),
    ] = None
    """
    Unrealised funding from funding rate (USD).
    """

    total_unrealized: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalUnrealized"),
        pydantic.Field(
            alias="totalUnrealized", description="Total USD value of unrealised funding and unrealised PnL."
        ),
    ] = None
    """
    Total USD value of unrealised funding and unrealised PnL.
    """

    total_unrealized_as_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalUnrealizedAsMargin"),
        pydantic.Field(
            alias="totalUnrealizedAsMargin",
            description="Unrealised pnl and unrealised funding that is usable as margin.",
        ),
    ] = None
    """
    Unrealised pnl and unrealised funding that is usable as margin.
    """

    margin_equity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="marginEquity"),
        pydantic.Field(
            alias="marginEquity", description="Balance Value in USD adjusted for haircut and unrealised profit/loss."
        ),
    ] = None
    """
    Balance Value in USD adjusted for haircut and unrealised profit/loss.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
