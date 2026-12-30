

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_entry_integer_integer import ApiResponseEntryIntegerInteger
from ..types.api_response_qos import ApiResponseQos
from ..types.rate_limit_rule import RateLimitRule
from .raw_client import AsyncRawQoSApiClient, RawQoSApiClient


OMIT = typing.cast(typing.Any, ...)


class QoSApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQoSApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQoSApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQoSApiClient
        """
        return self._raw_client

    def set_read(
        self, *, request: typing.Sequence[RateLimitRule], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[RateLimitRule]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, RateLimitRule

        client = FernApi()
        client.qo_s_api.set_read(
            request=[RateLimitRule()],
        )
        """
        _response = self._raw_client.set_read(request=request, request_options=request_options)
        return _response.data

    def enable_read(self, *, request: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.enable_read(
            request=True,
        )
        """
        _response = self._raw_client.enable_read(request=request, request_options=request_options)
        return _response.data

    def enable_dos(self, *, request: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.enable_dos(
            request=True,
        )
        """
        _response = self._raw_client.enable_dos(request=request, request_options=request_options)
        return _response.data

    def set_delivery(
        self, *, request: typing.Sequence[RateLimitRule], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[RateLimitRule]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, RateLimitRule

        client = FernApi()
        client.qo_s_api.set_delivery(
            request=[RateLimitRule()],
        )
        """
        _response = self._raw_client.set_delivery(request=request, request_options=request_options)
        return _response.data

    def enable_delivery(self, *, request: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.enable_delivery(
            request=True,
        )
        """
        _response = self._raw_client.enable_delivery(request=request, request_options=request_options)
        return _response.data

    def get_active_read_rate_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseEntryIntegerInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryIntegerInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.get_active_read_rate_limit()
        """
        _response = self._raw_client.get_active_read_rate_limit(request_options=request_options)
        return _response.data

    def get_active_dos_rate_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseEntryIntegerInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryIntegerInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.get_active_dos_rate_limit()
        """
        _response = self._raw_client.get_active_dos_rate_limit(request_options=request_options)
        return _response.data

    def get_active_delivery_rate_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseEntryIntegerInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryIntegerInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.get_active_delivery_rate_limit()
        """
        _response = self._raw_client.get_active_delivery_rate_limit(request_options=request_options)
        return _response.data

    def get_qos_conf(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseQos:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseQos
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.qo_s_api.get_qos_conf()
        """
        _response = self._raw_client.get_qos_conf(request_options=request_options)
        return _response.data


class AsyncQoSApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQoSApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQoSApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQoSApiClient
        """
        return self._raw_client

    async def set_read(
        self, *, request: typing.Sequence[RateLimitRule], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[RateLimitRule]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RateLimitRule

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.set_read(
                request=[RateLimitRule()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_read(request=request, request_options=request_options)
        return _response.data

    async def enable_read(self, *, request: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.enable_read(
                request=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_read(request=request, request_options=request_options)
        return _response.data

    async def enable_dos(self, *, request: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.enable_dos(
                request=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_dos(request=request, request_options=request_options)
        return _response.data

    async def set_delivery(
        self, *, request: typing.Sequence[RateLimitRule], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[RateLimitRule]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RateLimitRule

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.set_delivery(
                request=[RateLimitRule()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_delivery(request=request, request_options=request_options)
        return _response.data

    async def enable_delivery(self, *, request: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.enable_delivery(
                request=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_delivery(request=request, request_options=request_options)
        return _response.data

    async def get_active_read_rate_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseEntryIntegerInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryIntegerInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.get_active_read_rate_limit()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_read_rate_limit(request_options=request_options)
        return _response.data

    async def get_active_dos_rate_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseEntryIntegerInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryIntegerInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.get_active_dos_rate_limit()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_dos_rate_limit(request_options=request_options)
        return _response.data

    async def get_active_delivery_rate_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseEntryIntegerInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryIntegerInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.get_active_delivery_rate_limit()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_delivery_rate_limit(request_options=request_options)
        return _response.data

    async def get_qos_conf(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseQos:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseQos
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.qo_s_api.get_qos_conf()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_qos_conf(request_options=request_options)
        return _response.data
