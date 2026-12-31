

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.invitation import Invitation
from .raw_client import AsyncRawInvitationClient, RawInvitationClient


class InvitationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInvitationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInvitationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInvitationClient
        """
        return self._raw_client

    def _70a75c03e2ad242e0e34e19cf77634e4(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Invitation]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Invitation]
            List of invitations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invitation._70a75c03e2ad242e0e34e19cf77634e4()
        """
        _response = self._raw_client._70a75c03e2ad242e0e34e19cf77634e4(request_options=request_options)
        return _response.data

    def _7b1b910bde8f5786d1e384d3b54eded3(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the invitation to accept

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invitation._7b1b910bde8f5786d1e384d3b54eded3(
            id=1,
        )
        """
        _response = self._raw_client._7b1b910bde8f5786d1e384d3b54eded3(id, request_options=request_options)
        return _response.data

    def _0bc0d700ff5d27c25732c8094a005f03(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the invitation to reject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invitation._0bc0d700ff5d27c25732c8094a005f03(
            id=1,
        )
        """
        _response = self._raw_client._0bc0d700ff5d27c25732c8094a005f03(id, request_options=request_options)
        return _response.data


class AsyncInvitationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInvitationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInvitationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInvitationClient
        """
        return self._raw_client

    async def _70a75c03e2ad242e0e34e19cf77634e4(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Invitation]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Invitation]
            List of invitations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invitation._70a75c03e2ad242e0e34e19cf77634e4()


        asyncio.run(main())
        """
        _response = await self._raw_client._70a75c03e2ad242e0e34e19cf77634e4(request_options=request_options)
        return _response.data

    async def _7b1b910bde8f5786d1e384d3b54eded3(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the invitation to accept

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invitation._7b1b910bde8f5786d1e384d3b54eded3(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._7b1b910bde8f5786d1e384d3b54eded3(id, request_options=request_options)
        return _response.data

    async def _0bc0d700ff5d27c25732c8094a005f03(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the invitation to reject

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invitation._0bc0d700ff5d27c25732c8094a005f03(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._0bc0d700ff5d27c25732c8094a005f03(id, request_options=request_options)
        return _response.data
