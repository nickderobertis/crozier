

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawNtpClient, RawNtpClient
from .types.get_api_v2ntpclient_config_response import GetApiV2NtpclientConfigResponse
from .types.get_api_v2ntpclient_status_response import GetApiV2NtpclientStatusResponse


OMIT = typing.cast(typing.Any, ...)


class NtpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNtpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNtpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNtpClient
        """
        return self._raw_client

    def get_ntp_client_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NtpclientStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NtpclientStatusResponse
            The NTPClient's current status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ntp.get_ntp_client_status()
        """
        _response = self._raw_client.get_ntp_client_status(request_options=request_options)
        return _response.data

    def get_ntp_client_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NtpclientConfigResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NtpclientConfigResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ntp.get_ntp_client_configuration()
        """
        _response = self._raw_client.get_ntp_client_configuration(request_options=request_options)
        return _response.data

    def update_ntp_client_configuration(
        self,
        *,
        enabled: bool,
        server: str,
        port: float,
        interval: float,
        timeout: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        server : str
            Can be either an IP or a Domain Name

        port : float

        interval : float
            NTP Sync Interval in Milliseconds

        timeout : float
            NTP Sync Timeout in Milliseconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ntp.update_ntp_client_configuration(
            enabled=True,
            server="ntp_host_or_ip",
            port=123.0,
            interval=7200000.0,
            timeout=10000.0,
        )
        """
        _response = self._raw_client.update_ntp_client_configuration(
            enabled=enabled,
            server=server,
            port=port,
            interval=interval,
            timeout=timeout,
            request_options=request_options,
        )
        return _response.data


class AsyncNtpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNtpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNtpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNtpClient
        """
        return self._raw_client

    async def get_ntp_client_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NtpclientStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NtpclientStatusResponse
            The NTPClient's current status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ntp.get_ntp_client_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ntp_client_status(request_options=request_options)
        return _response.data

    async def get_ntp_client_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NtpclientConfigResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NtpclientConfigResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ntp.get_ntp_client_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ntp_client_configuration(request_options=request_options)
        return _response.data

    async def update_ntp_client_configuration(
        self,
        *,
        enabled: bool,
        server: str,
        port: float,
        interval: float,
        timeout: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        server : str
            Can be either an IP or a Domain Name

        port : float

        interval : float
            NTP Sync Interval in Milliseconds

        timeout : float
            NTP Sync Timeout in Milliseconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ntp.update_ntp_client_configuration(
                enabled=True,
                server="ntp_host_or_ip",
                port=123.0,
                interval=7200000.0,
                timeout=10000.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_ntp_client_configuration(
            enabled=enabled,
            server=server,
            port=port,
            interval=interval,
            timeout=timeout,
            request_options=request_options,
        )
        return _response.data
