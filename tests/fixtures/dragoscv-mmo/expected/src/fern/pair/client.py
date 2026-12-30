

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.pair_approve_response import PairApproveResponse
from ..types.pair_info import PairInfo
from ..types.pair_poll_response import PairPollResponse
from ..types.pair_request_response import PairRequestResponse
from .raw_client import AsyncRawPairClient, RawPairClient
from .types.pair_deny_response import PairDenyResponse
from .types.pair_list_pending_response import PairListPendingResponse


OMIT = typing.cast(typing.Any, ...)


class PairClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPairClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPairClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPairClient
        """
        return self._raw_client

    def info(self, *, request_options: typing.Optional[RequestOptions] = None) -> PairInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairInfo
            Server identity

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.info()
        """
        _response = self._raw_client.info(request_options=request_options)
        return _response.data

    def request(
        self,
        *,
        device_name: typing.Optional[str] = OMIT,
        platform: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PairRequestResponse:
        """
        Parameters
        ----------
        device_name : typing.Optional[str]

        platform : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairRequestResponse
            Code issued (valid for 10 minutes)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.request()
        """
        _response = self._raw_client.request(
            device_name=device_name, platform=platform, request_options=request_options
        )
        return _response.data

    def poll(
        self, *, code: str, secret: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PairPollResponse:
        """
        On approval the device token is handed over exactly once, then the entry is deleted.

        Parameters
        ----------
        code : str

        secret : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairPollResponse
            Pairing state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.poll(
            code="code",
            secret="secret",
        )
        """
        _response = self._raw_client.poll(code=code, secret=secret, request_options=request_options)
        return _response.data

    def approve_by_query(
        self, *, code: str, t: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PairApproveResponse:
        """
        Parameters
        ----------
        code : str

        t : str
            Device token (constant-time compared).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairApproveResponse
            Approved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.approve_by_query(
            code="code",
            t="t",
        )
        """
        _response = self._raw_client.approve_by_query(code=code, t=t, request_options=request_options)
        return _response.data

    def approve(self, *, code: str, request_options: typing.Optional[RequestOptions] = None) -> PairApproveResponse:
        """
        Parameters
        ----------
        code : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairApproveResponse
            Approved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.approve(
            code="code",
        )
        """
        _response = self._raw_client.approve(code=code, request_options=request_options)
        return _response.data

    def deny(self, *, code: str, request_options: typing.Optional[RequestOptions] = None) -> PairDenyResponse:
        """
        Parameters
        ----------
        code : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairDenyResponse
            Result; `ok` is false when the code was unknown or expired

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.deny(
            code="code",
        )
        """
        _response = self._raw_client.deny(code=code, request_options=request_options)
        return _response.data

    def list_pending(self, *, request_options: typing.Optional[RequestOptions] = None) -> PairListPendingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairListPendingResponse
            Pending requests

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.pair.list_pending()
        """
        _response = self._raw_client.list_pending(request_options=request_options)
        return _response.data


class AsyncPairClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPairClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPairClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPairClient
        """
        return self._raw_client

    async def info(self, *, request_options: typing.Optional[RequestOptions] = None) -> PairInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairInfo
            Server identity

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.info()


        asyncio.run(main())
        """
        _response = await self._raw_client.info(request_options=request_options)
        return _response.data

    async def request(
        self,
        *,
        device_name: typing.Optional[str] = OMIT,
        platform: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PairRequestResponse:
        """
        Parameters
        ----------
        device_name : typing.Optional[str]

        platform : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairRequestResponse
            Code issued (valid for 10 minutes)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.request()


        asyncio.run(main())
        """
        _response = await self._raw_client.request(
            device_name=device_name, platform=platform, request_options=request_options
        )
        return _response.data

    async def poll(
        self, *, code: str, secret: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PairPollResponse:
        """
        On approval the device token is handed over exactly once, then the entry is deleted.

        Parameters
        ----------
        code : str

        secret : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairPollResponse
            Pairing state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.poll(
                code="code",
                secret="secret",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.poll(code=code, secret=secret, request_options=request_options)
        return _response.data

    async def approve_by_query(
        self, *, code: str, t: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PairApproveResponse:
        """
        Parameters
        ----------
        code : str

        t : str
            Device token (constant-time compared).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairApproveResponse
            Approved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.approve_by_query(
                code="code",
                t="t",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_by_query(code=code, t=t, request_options=request_options)
        return _response.data

    async def approve(
        self, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PairApproveResponse:
        """
        Parameters
        ----------
        code : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairApproveResponse
            Approved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.approve(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve(code=code, request_options=request_options)
        return _response.data

    async def deny(self, *, code: str, request_options: typing.Optional[RequestOptions] = None) -> PairDenyResponse:
        """
        Parameters
        ----------
        code : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairDenyResponse
            Result; `ok` is false when the code was unknown or expired

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.deny(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deny(code=code, request_options=request_options)
        return _response.data

    async def list_pending(self, *, request_options: typing.Optional[RequestOptions] = None) -> PairListPendingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PairListPendingResponse
            Pending requests

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.pair.list_pending()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_pending(request_options=request_options)
        return _response.data
