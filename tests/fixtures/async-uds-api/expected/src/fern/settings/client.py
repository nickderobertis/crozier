

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.company_settings import CompanySettings
from .raw_client import AsyncRawSettingsClient, RawSettingsClient


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def get_company_settings(
        self, *, origin_request_id: str, timestamp: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> CompanySettings:
        """
        Acquisition of company settings, marketing settings and promo code for invitations.
        Marketing settings can be configured in [UDS Business](https://admin.uds.app/admin/options/loyalty-program/bonus).

        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompanySettings
            Settings.

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.settings.get_company_settings(
            origin_request_id="X-Origin-Request-Id",
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.get_company_settings(
            origin_request_id=origin_request_id, timestamp=timestamp, request_options=request_options
        )
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def get_company_settings(
        self, *, origin_request_id: str, timestamp: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> CompanySettings:
        """
        Acquisition of company settings, marketing settings and promo code for invitations.
        Marketing settings can be configured in [UDS Business](https://admin.uds.app/admin/options/loyalty-program/bonus).

        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompanySettings
            Settings.

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.settings.get_company_settings(
                origin_request_id="X-Origin-Request-Id",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_company_settings(
            origin_request_id=origin_request_id, timestamp=timestamp, request_options=request_options
        )
        return _response.data
