

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.fast_offbox_templatesets_response import FastOffboxTemplatesetsResponse
from .raw_client import AsyncRawOffboxTemplatesetsManagementClient, RawOffboxTemplatesetsManagementClient
from .types.fast_offbox_templatesets_methods_item import FastOffboxTemplatesetsMethodsItem


OMIT = typing.cast(typing.Any, ...)


class OffboxTemplatesetsManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOffboxTemplatesetsManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOffboxTemplatesetsManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOffboxTemplatesetsManagementClient
        """
        return self._raw_client

    def post_fast_offbox_templates(
        self,
        *,
        methods: typing.Sequence[FastOffboxTemplatesetsMethodsItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FastOffboxTemplatesetsResponse:
        """
        Intended for managing Offbox Templatesets.

        Parameters
        ----------
        methods : typing.Sequence[FastOffboxTemplatesetsMethodsItem]
            a list of methods for Offbox Templates management

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastOffboxTemplatesetsResponse
            The rendered Templates as an array of JSON objects

        Examples
        --------
        from fern.offbox_templatesets_management import (
            FastOffboxTemplatesetsMethodsItem,
        )

        from fern import FernApi

        client = FernApi()
        client.offbox_templatesets_management.post_fast_offbox_templates(
            methods=[FastOffboxTemplatesetsMethodsItem()],
        )
        """
        _response = self._raw_client.post_fast_offbox_templates(methods=methods, request_options=request_options)
        return _response.data


class AsyncOffboxTemplatesetsManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOffboxTemplatesetsManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOffboxTemplatesetsManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOffboxTemplatesetsManagementClient
        """
        return self._raw_client

    async def post_fast_offbox_templates(
        self,
        *,
        methods: typing.Sequence[FastOffboxTemplatesetsMethodsItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FastOffboxTemplatesetsResponse:
        """
        Intended for managing Offbox Templatesets.

        Parameters
        ----------
        methods : typing.Sequence[FastOffboxTemplatesetsMethodsItem]
            a list of methods for Offbox Templates management

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastOffboxTemplatesetsResponse
            The rendered Templates as an array of JSON objects

        Examples
        --------
        import asyncio

        from fern.offbox_templatesets_management import (
            FastOffboxTemplatesetsMethodsItem,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.offbox_templatesets_management.post_fast_offbox_templates(
                methods=[FastOffboxTemplatesetsMethodsItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_fast_offbox_templates(methods=methods, request_options=request_options)
        return _response.data
