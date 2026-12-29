

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMarketClient, RawMarketClient
from .types.get_alert_market_configuration_alert_system_user_id_response import (
    GetAlertMarketConfigurationAlertSystemUserIdResponse,
)


class MarketClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMarketClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMarketClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMarketClient
        """
        return self._raw_client

    def retrieve_market_data_configuration_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAlertMarketConfigurationAlertSystemUserIdResponse:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAlertMarketConfigurationAlertSystemUserIdResponse
            A JSON document that conforms to the market-data-configuration schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.market.retrieve_market_data_configuration_for_user(
            alert_system="alert_system",
            user_id="user_id",
        )
        """
        _response = self._raw_client.retrieve_market_data_configuration_for_user(
            alert_system, user_id, request_options=request_options
        )
        return _response.data


class AsyncMarketClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMarketClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMarketClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMarketClient
        """
        return self._raw_client

    async def retrieve_market_data_configuration_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAlertMarketConfigurationAlertSystemUserIdResponse:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAlertMarketConfigurationAlertSystemUserIdResponse
            A JSON document that conforms to the market-data-configuration schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.market.retrieve_market_data_configuration_for_user(
                alert_system="alert_system",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_market_data_configuration_for_user(
            alert_system, user_id, request_options=request_options
        )
        return _response.data
