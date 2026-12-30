# Reference
## Trading
<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L90-L130">get_trade_history_market_data</a>(...) -> SuccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns the most recent 100 trades prior to the specified lastTime value up to past 7 days or recent trading engine restart (whichever is sooner).<br>If no lastTime specified, it will return 100 most recent trades.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_trade_history_market_data(
    symbol="The symbol of the Futures",
    last_time="Returns the last 100 trades from the specified lastTime value.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**last_time:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L132-L163">get_orderbook_market_data</a>(...) -> OrderbookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns the entire non-cumulative order book of currently listed Futures contracts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_orderbook_market_data(
    symbol="The symbol of the Futures",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L165-L190">get_tickers_market_data</a>() -> TickersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns current market data for all currently listed Futures contracts and indices.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_tickers_market_data()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L192-L223">get_tickers_by_symbol_market_data</a>(...) -> TickersItems</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns current market data for all currently listed Futures contracts and indices.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_tickers_by_symbol_market_data(
    symbol="symbol",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L225-L252">get_instrument_instrument_details</a>() -> InstrumentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns specifications for all currently listed Futures contracts and indices.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_instrument_instrument_details()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L254-L279">get_instrument_status_list_instrument_details</a>() -> InstrumentStatusResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_instrument_status_list_instrument_details()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L281-L312">get_instrument_status_instrument_details</a>(...) -> TradeableResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_instrument_status_instrument_details(
    tradeable="tradeable",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tradeable:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L314-L341">get_fee_schedules_fee_schedules</a>() -> FeeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint lists all fee schedules.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_fee_schedules_fee_schedules()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L343-L370">get_fee_schedules_volumes_fee_schedules</a>() -> FeeVolumeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your fee schedule volumes for each fee schedule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_fee_schedules_volumes_fee_schedules()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L372-L399">get_wallets_account_information</a>() -> AccountsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns key information relating to all your accounts which may either be cash accounts or margin accounts. This includes digital asset balances, instrument balances, margin requirements, margin trigger estimates and auxiliary information such as available funds, PnL of open positions and portfolio value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_wallets_account_information()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L401-L428">get_open_positions_account_information</a>() -> OpenPositionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns the size and average entry price of all open positions in Futures contracts. This includes Futures contracts that have matured but have not yet been settled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_open_positions_account_information()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L430-L457">get_position_percentile_account_information</a>() -> PositionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns the percentile of the open position in case of unwinding.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_position_percentile_account_information()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L459-L498">batch_order_management_order_management</a>(...) -> BatchOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows sending limit or stop order(s) and/or cancelling open order(s) and/or editing open order(s) for a currently listed Futures contract in batch.<br>When editing an order, if the trailingStopMaxDeviation and trailingStopDeviationUnit parameters are sent unchanged, the system will recalculate a new stop price upon successful order modification.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.batch_order_management_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**process_before:** `typing.Optional[str]` — The time before which the request should be processed, otherwise it is rejected.
    
</dd>
</dl>

<dl>
<dd>

**json:** `typing.Optional[str]` — This parameter is required to be encoded as a JSON string.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L500-L530">batch_order_cancel_order_management</a>(...) -> CancelOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows cancelling orders which are associated with a future's contract or a margin account. If no arguments are specified all open orders will be cancelled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.batch_order_cancel_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `typing.Optional[str]` — A futures product to cancel all open orders.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L532-L562">dead_mans_switch_order_management</a>(...) -> DeadManSwitchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint provides a Dead Man's Switch mechanism to protect the user from network malfunctions. The user can send a request with a timeout in seconds which will trigger a countdown timer that will cancel all user orders when timeout expires. The user has to keep sending request to push back the timeout expiration or they can deactivate the mechanism by specifying a timeout of zero (0).<br>The recommended mechanism usage is making a call every 15 to 20 seconds and provide a timeout of 60 seconds. This allows the user to keep the orders in place on a brief network failure, while keeping them safe in case of a network breakdown.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.dead_mans_switch_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**timeout:** `typing.Optional[str]` — The timeout specified in seconds.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L564-L607">cancel_order_order_management</a>(...) -> CancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows cancelling an open order for a Futures contract.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.cancel_order_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_id:** `typing.Optional[str]` — The unique identifier of the order to be cancelled.
    
</dd>
</dl>

<dl>
<dd>

**cli_ord_id:** `typing.Optional[str]` — The client unique identifier of the order to be cancelled.
    
</dd>
</dl>

<dl>
<dd>

**process_before:** `typing.Optional[datetime.datetime]` — The time before which the request should be processed; otherwise, it is rejected
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L609-L680">edit_order_order_management</a>(...) -> EditOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows editing an existing order for a currently listed Futures contract.<br>When editing an order, if the trailingStopMaxDeviation and trailingStopDeviationUnit parameters are sent unchanged, the system will recalculate a new stop price upon successful order modification.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.edit_order_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**process_before:** `typing.Optional[datetime.datetime]` — The time before which the request should be processed; otherwise, it is rejected.
    
</dd>
</dl>

<dl>
<dd>

**order_id:** `typing.Optional[str]` — ID of the order you wish to edit. Required if `cliOrdId` is not included.
    
</dd>
</dl>

<dl>
<dd>

**cli_ord_id:** `typing.Optional[str]` — The order identity specified by the user. It must be globally unique. Required if `orderId` is not included.
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[float]` — The size associated with the order.
    
</dd>
</dl>

<dl>
<dd>

**limit_price:** `typing.Optional[float]` — The limit price associated with the order. Must not exceed the tick size of the contract.
    
</dd>
</dl>

<dl>
<dd>

**stop_price:** `typing.Optional[float]` — The stop price associated with a stop order. Required if the old `orderType` is stp. Must not exceed the tick size of the contract. For stp orders, `limitPrice` is also required and denotes the worst price at which the stp order can get filled.
    
</dd>
</dl>

<dl>
<dd>

**trailing_stop_max_deviation:** `typing.Optional[float]` — Maximum value of 50%, minimum value of 0.1% for 'PERCENT' `maxDeviationUnit`. Relevant only for trailing stop orders.
    
</dd>
</dl>

<dl>
<dd>

**trailing_stop_deviation_unit:** `typing.Optional[EditOrderTrailingStopDeviationUnit]` — Defines how the trailing trigger price is calculated from the requested trigger signal. Relevant only for trailing stop orders.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L682-L709">open_order_order_management</a>() -> OpenOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns information on all open orders for all Futures contracts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.open_order_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L711-L812">send_order_order_management</a>(...) -> SendOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows sending a limit, stop, take profit or immediate-or-cancel order for a currently listed Futures contract.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.send_order_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**process_before:** `typing.Optional[datetime.datetime]` — The time before which the request should be processed; otherwise, it is rejected.
    
</dd>
</dl>

<dl>
<dd>

**order_type:** `typing.Optional[SendOrderRequestOrderType]` — The type of order.
    
</dd>
</dl>

<dl>
<dd>

**symbol:** `typing.Optional[str]` — The symbol of the Futures.
    
</dd>
</dl>

<dl>
<dd>

**side:** `typing.Optional[SendOrderRequestSide]` — The direction of the order.
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[float]` — The size associated with the order. Note that different Futures have different contract sizes.
    
</dd>
</dl>

<dl>
<dd>

**limit_price:** `typing.Optional[float]` — The limit price associated with the order. For stop orders, this denotes the worst price for the stp or take_profit order. If no limitPrice is provided, the stp or take_profit order will trigger a market order. Leave undefined for trailing_stop orders.
    
</dd>
</dl>

<dl>
<dd>

**stop_price:** `typing.Optional[float]` — The stop price associated with a stop or take profit order. Required if orderType is stp or take_profit; leave undefined for trailing_stop orders.
    
</dd>
</dl>

<dl>
<dd>

**cli_ord_id:** `typing.Optional[str]` — The unique order identifier specified by the user.
    
</dd>
</dl>

<dl>
<dd>

**trigger_signal:** `typing.Optional[SendOrderRequestTriggerSignal]` — The signal used for triggering stp, take_profit, or trailing_stop orders.
    
</dd>
</dl>

<dl>
<dd>

**reduce_only:** `typing.Optional[bool]` — Set as true if the order should only reduce an existing position; any order increasing a position will be rejected.
    
</dd>
</dl>

<dl>
<dd>

**trailing_stop_max_deviation:** `typing.Optional[float]` — Maximum value of 50%, minimum value of 0.1% for 'PERCENT' maxDeviationUnit. Required if order type is trailing_stop.
    
</dd>
</dl>

<dl>
<dd>

**trailing_stop_deviation_unit:** `typing.Optional[SendOrderRequestTrailingStopDeviationUnit]` — Defines how the trailing trigger price is calculated from the requested trigger signal. Required if order type is trailing_stop.
    
</dd>
</dl>

<dl>
<dd>

**limit_price_offset_value:** `typing.Optional[float]` — Can only be set for triggers (e.g., order types take_profit, stop, and trailing_stop). Defines a relative limit price based on the trigger stopPrice. The offset can be positive or negative, with potential restrictions on value depending on limitPriceOffsetUnit.
    
</dd>
</dl>

<dl>
<dd>

**limit_price_offset_unit:** `typing.Optional[SendOrderRequestLimitPriceOffsetUnit]` — Defines the unit for the relative limit price distance from the trigger's stopPrice. Must be set together with limitPriceOffsetValue.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L814-L853">get_specific_orders_status_order_management</a>(...) -> OrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns information on specified orders which are open or were filled/cancelled in the last 5 seconds.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_specific_orders_status_order_management()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_ids:** `typing.Optional[typing.List[str]]` — UIDs associated with orders or triggers.
    
</dd>
</dl>

<dl>
<dd>

**cli_ord_ids:** `typing.Optional[typing.List[str]]` — Client Order IDs associated with orders or triggers.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L855-L922">get_initial_margin_requirements_order_management</a>(...) -> OrderMarginResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get initial margin requirements.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.trading import GetDerivativesApiV3InitialmarginRequestOrderType, GetDerivativesApiV3InitialmarginRequestSide

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_initial_margin_requirements_order_management(
    order_type=GetDerivativesApiV3InitialmarginRequestOrderType.LMT,
    symbol="BTCUSD",
    side=GetDerivativesApiV3InitialmarginRequestSide.BUY,
    size=1,
    limit_price=50000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_type:** `GetDerivativesApiV3InitialmarginRequestOrderType` — The order type.
    
</dd>
</dl>

<dl>
<dd>

**symbol:** `str` — The symbol of the Futures.
    
</dd>
</dl>

<dl>
<dd>

**side:** `GetDerivativesApiV3InitialmarginRequestSide` — The direction of the order.
    
</dd>
</dl>

<dl>
<dd>

**size:** `float` — The size associated with the order.
    
</dd>
</dl>

<dl>
<dd>

**limit_price:** `typing.Optional[float]` — The limit price associated with the order.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L924-L975">get_maximum_order_size_order_management</a>(...) -> MaxOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is only supported for multi-collateral futures.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.trading import GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_maximum_order_size_order_management(
    order_type=GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType.LMT,
    symbol="BTCUSD",
    limit_price=50000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_type:** `GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType` — The order type.
    
</dd>
</dl>

<dl>
<dd>

**symbol:** `str` — The symbol of the Futures.
    
</dd>
</dl>

<dl>
<dd>

**limit_price:** `typing.Optional[float]` — The limit price associated with the order.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L977-L1013">subaccount_status_subaccounts</a>(...) -> bool</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enable or disable trading on a subaccount
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.subaccount_status_subaccounts(
    subaccount_uid="subaccountUid",
    trading_enabled=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subaccount_uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**trading_enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1015-L1042">get_subaccounts_subaccounts</a>() -> SubaccountsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return information about subaccounts, including balances and UIDs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_subaccounts_subaccounts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1044-L1096">initiate_wallet_transfer_transfers</a>(...) -> GeneralResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to transfer funds between two margin accounts with the same collateral currency, or between a margin account and your cash account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.initiate_wallet_transfer_transfers(
    from_account="fromAccount",
    to_account="toAccount",
    unit="unit",
    amount="amount",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**from_account:** `str` — The wallet (cash or margin account) from which funds should be debited
    
</dd>
</dl>

<dl>
<dd>

**to_account:** `str` — The wallet (cash or margin account) to which funds should be credited
    
</dd>
</dl>

<dl>
<dd>

**unit:** `str` — The currency unit to transfer
    
</dd>
</dl>

<dl>
<dd>

**amount:** `str` — The amount to transfer
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1098-L1165">transfer_subaacount_transfers</a>(...) -> GeneralResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to transfer funds between the current account and a sub account, between two margin accounts with the same collateral currency, or between a margin account and your cash account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.transfer_subaacount_transfers(
    from_user="fromUser",
    to_user="toUser",
    from_account="fromAccount",
    to_account="toAccount",
    unit="unit",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**from_user:** `str` — The user account (this or a sub account) from which funds should be debited
    
</dd>
</dl>

<dl>
<dd>

**to_user:** `str` — The user account (this or a sub account) to which funds should be credited
    
</dd>
</dl>

<dl>
<dd>

**from_account:** `str` — The wallet (cash or margin account) from which funds should be debited
    
</dd>
</dl>

<dl>
<dd>

**to_account:** `str` — The wallet (cash or margin account) to which funds should be credited
    
</dd>
</dl>

<dl>
<dd>

**unit:** `str` — The currency unit to transfer
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[str]` — The amount to transfer
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1167-L1213">initiate_withdrawal_to_spot_wallet_transfers</a>(...) -> GeneralResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to request to withdraw digital assets to your Kraken Spot wallet.<br>Wallet names can be found in the 'accounts' structure in the Get Wallets /accounts response.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.initiate_withdrawal_to_spot_wallet_transfers(
    currency="currency",
    amount="amount",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**currency:** `str` — The digital asset that shall be withdrawn back to spot wallet.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `str` — The amount of currency that shall be withdrawn back to spot wallet.
    
</dd>
</dl>

<dl>
<dd>

**source_wallet:** `typing.Optional[str]` — The wallet from which the funds shall be withdrawn back to spot wallet. Default is "cash" wallet.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1215-L1242">this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program</a>() -> GetDerivativesApiV3AssignmentprogramCurrentResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1244-L1313">this_endpoint_adds_an_assignment_program_preference_assignment_program</a>(...) -> PostDerivativesApiV3AssignmentprogramAddResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.this_endpoint_adds_an_assignment_program_preference_assignment_program()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_type:** `typing.Optional[str]` — Type of contract for the assignment program preference. Options can be found in the 'accounts' structure in the Get Wallets /accounts response.
    
</dd>
</dl>

<dl>
<dd>

**contract:** `typing.Optional[str]` — A specific contract for this assignment program preference. Required for "flex" contracts if base/quote currencies are not included.
    
</dd>
</dl>

<dl>
<dd>

**max_size:** `typing.Optional[float]` — The maximum size for an assignment.
    
</dd>
</dl>

<dl>
<dd>

**max_position:** `typing.Optional[float]` — The maximum position.
    
</dd>
</dl>

<dl>
<dd>

**accept_long:** `typing.Optional[bool]` — Indicates if long positions are accepted. This field is required.
    
</dd>
</dl>

<dl>
<dd>

**accept_short:** `typing.Optional[bool]` — Indicates if short positions are accepted. This field is required.
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[str]` — When the program preference is valid. This field is required.
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Indicates if the assignment is enabled. This field is required.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1315-L1344">deletes_an_assignment_program_preference_assignment_program</a>(...) -> PostDerivativesApiV3AssignmentprogramDeleteResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.deletes_an_assignment_program_preference_assignment_program()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1346-L1373">lists_all_changes_in_assignment_program_preferences_assignment_program</a>() -> GetDerivativesApiV3AssignmentprogramHistoryResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.lists_all_changes_in_assignment_program_preferences_assignment_program()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1375-L1400">pnlpreferences_multi_collateral</a>() -> GetDerivativesApiV3PnlpreferencesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.pnlpreferences_multi_collateral()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1402-L1439">set_pnl_currency_multi_collateral</a>(...) -> GeneralResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The PNL currency preference is used to determine which currency to pay out when realizing PNL gains. Calling this API can result in the following error codes:<br>87: Contract does not exist<br>88: Contract not a multi-collateral futures contract<br>89: Currency does not exist<br>90: Currency is not enabled for multi-collateral futures<br>41: Would cause liquidation
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.set_pnl_currency_multi_collateral()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**preference:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1441-L1468">get_the_leverage_setting_for_a_market_multi_collateral</a>() -> GetDerivativesApiV3LeveragepreferencesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_the_leverage_setting_for_a_market_multi_collateral()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1470-L1506">set_the_leverage_setting_for_a_market_multi_collateral</a>(...) -> GeneralResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets a contract's margin mode, either 'isolated' or 'cross' margin.<br>When specifying a max leverage, the contract's margin mode will be isolated.<br>Calling this endpoint can result in the following error codes:<br>87: Contract does not exist<br>88: Contract not a multi-collateral futures contract<br>41: Would cause liquidation
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.set_the_leverage_setting_for_a_market_multi_collateral(
    symbol="symbol",
    max_leverage=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**max_leverage:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1508-L1533">platefroms_notifications_general</a>() -> GetDerivativesApiV3NotificationsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.platefroms_notifications_general()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1535-L1568">get_your_fills_historical_data</a>(...) -> GetDerivativesApiV3FillsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint returns information on your filled orders for all futures contracts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_your_fills_historical_data(
    last_fill_time="lastFillTime",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**last_fill_time:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1570-L1599">historical_funding_rates</a>(...) -> GetDerivativesApiV3HistoricalfundingratesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.historical_funding_rates(
    symbol="symbol",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1601-L1630">get_current_self_trade_strategy</a>(...) -> GetDerivativesApiV3SelfTradeStrategyResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.get_current_self_trade_strategy(
    symbol="symbol",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trading.<a href="src/fern/trading/client.py#L1632-L1666">update_self_trade_strategy</a>(...) -> PutDerivativesApiV3SelfTradeStrategyResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.trading import PutDerivativesApiV3SelfTradeStrategyRequestStartegy

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trading.update_self_trade_strategy(
    startegy=PutDerivativesApiV3SelfTradeStrategyRequestStartegy.REJECT_MAKER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**startegy:** `PutDerivativesApiV3SelfTradeStrategyRequestStartegy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## History
<details><summary><code>client.history.<a href="src/fern/history/client.py#L38-L105">get_execution_events_account_history</a>(...) -> ExecutionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists executions/trades for authenticated account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.get_execution_events_account_history(
    since=1609459200000,
    before=1612137600000,
    continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
    count=100,
    tradeable="BTC-USD",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3ExecutionsRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**continuation_token:** `typing.Optional[str]` — Continuation token from the Next-Continuation-Token header used to continue listing events.
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**tradeable:** `typing.Optional[str]` — If present, events of other tradeables are filtered out.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L107-L172">get_order_events_account_history</a>(...) -> ExecutionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.get_order_events_account_history(
    since=1609459200000,
    before=1612137600000,
    continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
    count=100,
    tradeable="BTC-USD",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3OrdersRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**continuation_token:** `typing.Optional[str]` — Continuation token from the Next-Continuation-Token header used to continue listing events.
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**tradeable:** `typing.Optional[str]` — If present, events of other tradeables are filtered out.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L174-L239">get_trigger_events_account_history</a>(...) -> ExecutionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.get_trigger_events_account_history(
    since=1609459200000,
    before=1612137600000,
    continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
    count=100,
    tradeable="BTC-USD",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3TriggersRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**continuation_token:** `typing.Optional[str]` — Continuation token from the Next-Continuation-Token header used to continue listing events.
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**tradeable:** `typing.Optional[str]` — If present, events of other tradeables are filtered out.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L241-L295">get_account_logs_account_history</a>(...) -> GetApiHistoryV3AccountLogResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists account log entries, paged by timestamp or by ID.<br>To request entries by time range, use the since and before parameters. To request entries by ID range, use the from and to parameters. Any combination of since, before, from and to can be used to restrict the requested range of entries.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.get_account_logs_account_history(
    since=1609459200000,
    before=1612137600000,
    count=100,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3AccountLogRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**info:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L297-L322">get_account_logs_csv_account_history</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists recent account log entries in CSV format.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.get_account_logs_csv_account_history()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L324-L386">get_public_execution_events_market_history</a>(...) -> ExecutionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.get_public_execution_events_market_history(
    tradeable="tradeable",
    since=1609459200000,
    before=1612137600000,
    count=100,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tradeable:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**continution_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L388-L450">lists_order_events_for_a_market_market_history</a>(...) -> ExecutionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.lists_order_events_for_a_market_market_history(
    tradeable="tradeable",
    since=1609459200000,
    before=1612137600000,
    count=100,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tradeable:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**continution_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.history.<a href="src/fern/history/client.py#L452-L514">lists_price_events_for_a_market_market_history</a>(...) -> ExecutionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.history.lists_price_events_for_a_market_market_history(
    tradeable="tradeable",
    since=1609459200000,
    before=1612137600000,
    count=100,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tradeable:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[int]` — Timestamp in milliseconds to start listing events from.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[int]` — Timestamp in milliseconds to stop listing events before.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort]` — Determines the order of events in the response.
    
</dd>
</dl>

<dl>
<dd>

**continution_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — The maximum number of results to return. The upper bound is determined by a global limit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Charts
<details><summary><code>client.charts.<a href="src/fern/charts/client.py#L41-L68">tick_types_candles</a>() -> typing.List[GetApiChartsV1ResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all available tick types to use with the markets endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.charts.tick_types_candles()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charts.<a href="src/fern/charts/client.py#L70-L106">markets_candles</a>(...) -> typing.List[GetApiChartsV1TickTypeResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Markets available for specified tick type.<br>List of available tick types can be fetched from the tick types endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.charts import GetApiChartsV1TickTypeRequestTickType

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.charts.markets_candles(
    tick_type=GetApiChartsV1TickTypeRequestTickType.SPOT,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tick_type:** `GetApiChartsV1TickTypeRequestTickType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charts.<a href="src/fern/charts/client.py#L108-L148">resolutions_candles</a>(...) -> typing.List[GetApiChartsV1TickTypeSymbolResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Candle resolutions available for specified tick type and market.<br>List of available tick types can be fetched from the tick types endpoint. List of available markets can be fetched from the markets endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.charts import GetApiChartsV1TickTypeSymbolRequestTickType

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.charts.resolutions_candles(
    tick_type=GetApiChartsV1TickTypeSymbolRequestTickType.SPOT,
    symbol="symbol",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tick_type:** `GetApiChartsV1TickTypeSymbolRequestTickType` 
    
</dd>
</dl>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charts.<a href="src/fern/charts/client.py#L150-L199">market_candles_candles</a>(...) -> Candles</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Candles for specified tick type, market, and resolution.<br>List of available tick types can be fetched from the tick types endpoint. List of available markets can be fetched from the markets endpoint. List of available resolutions can be fetched from the resolutions endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.charts import GetApiChartsV1TickTypeSymbolResolutionRequestTickType, GetApiChartsV1TickTypeSymbolResolutionRequestResolution

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.charts.market_candles_candles(
    tick_type=GetApiChartsV1TickTypeSymbolResolutionRequestTickType.SPOT,
    symbol="symbol",
    resolution=GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_M,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tick_type:** `GetApiChartsV1TickTypeSymbolResolutionRequestTickType` 
    
</dd>
</dl>

<dl>
<dd>

**symbol:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**resolution:** `GetApiChartsV1TickTypeSymbolResolutionRequestResolution` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charts.<a href="src/fern/charts/client.py#L201-L245">get_liquidity_pool_statistic_anlytics</a>(...) -> PoolStatistics</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.charts.get_liquidity_pool_statistic_anlytics(
    since=1000000,
    interval=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**since:** `int` — Epoch time in seconds.
    
</dd>
</dl>

<dl>
<dd>

**interval:** `int` — Resolution in seconds.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[int]` — Epoch time in seconds, default is now.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charts.<a href="src/fern/charts/client.py#L247-L305">market_analytics_divided_into_time_buckets_anlytics</a>(...) -> PoolStatistics</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.charts import GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType

client = FernApi(
    api_key="<value>",
    authent="<Authent>",
    environment=FernApiEnvironment.DEFAULT,
)

client.charts.market_analytics_divided_into_time_buckets_anlytics(
    symbol="symbol",
    analytics_type=GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.OPEN_INTEREST,
    since=1000000,
    interval=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**symbol:** `str` — Market symbol
    
</dd>
</dl>

<dl>
<dd>

**analytics_type:** `GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType` — Type of analytics
    
</dd>
</dl>

<dl>
<dd>

**since:** `int` — Epoch time in seconds
    
</dd>
</dl>

<dl>
<dd>

**interval:** `int` — Resolution in seconds
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[int]` — Epoch time in seconds, default now
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

