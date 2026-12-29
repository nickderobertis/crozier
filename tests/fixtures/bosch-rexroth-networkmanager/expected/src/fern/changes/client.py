

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawChangesClient, RawChangesClient


OMIT = typing.cast(typing.Any, ...)


class ChangesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChangesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChangesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChangesClient
        """
        return self._raw_client

    def get_change(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Gets information if network configuration has been changed.

        Parameters
        ----------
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
        client.changes.get_change()
        """
        _response = self._raw_client.get_change(request_options=request_options)
        return _response.data

    def update_changes(
        self,
        *,
        applied: typing.Optional[bool] = OMIT,
        discarded: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Apply or Discard changes done before. If both are set identically (applied and discarded true/applied and discarded false) an error is reported. The network settings are only saved if "applied" is set to "true"

        Parameters
        ----------
        applied : typing.Optional[bool]
            Apply changes

        discarded : typing.Optional[bool]
            Discard changes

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
        client.changes.update_changes(
            applied=False,
            discarded=False,
        )
        """
        _response = self._raw_client.update_changes(
            applied=applied, discarded=discarded, request_options=request_options
        )
        return _response.data


class AsyncChangesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChangesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChangesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChangesClient
        """
        return self._raw_client

    async def get_change(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Gets information if network configuration has been changed.

        Parameters
        ----------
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
            await client.changes.get_change()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_change(request_options=request_options)
        return _response.data

    async def update_changes(
        self,
        *,
        applied: typing.Optional[bool] = OMIT,
        discarded: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Apply or Discard changes done before. If both are set identically (applied and discarded true/applied and discarded false) an error is reported. The network settings are only saved if "applied" is set to "true"

        Parameters
        ----------
        applied : typing.Optional[bool]
            Apply changes

        discarded : typing.Optional[bool]
            Discard changes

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
            await client.changes.update_changes(
                applied=False,
                discarded=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_changes(
            applied=applied, discarded=discarded, request_options=request_options
        )
        return _response.data
