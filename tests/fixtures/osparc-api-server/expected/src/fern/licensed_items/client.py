

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.licensed_item_checkout_get import LicensedItemCheckoutGet
from ..types.page_licensed_item_get import PageLicensedItemGet
from .raw_client import AsyncRawLicensedItemsClient, RawLicensedItemsClient


class LicensedItemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLicensedItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLicensedItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLicensedItemsClient
        """
        return self._raw_client

    def get_licensed_items(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageLicensedItemGet:
        """
        Get all licensed items

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageLicensedItemGet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.licensed_items.get_licensed_items()
        """
        _response = self._raw_client.get_licensed_items(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def release_licensed_item(
        self,
        licensed_item_id: str,
        licensed_item_checkout_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LicensedItemCheckoutGet:
        """
        Release previously checked out licensed item

        Parameters
        ----------
        licensed_item_id : str

        licensed_item_checkout_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicensedItemCheckoutGet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.licensed_items.release_licensed_item(
            licensed_item_id="licensed_item_id",
            licensed_item_checkout_id="licensed_item_checkout_id",
        )
        """
        _response = self._raw_client.release_licensed_item(
            licensed_item_id, licensed_item_checkout_id, request_options=request_options
        )
        return _response.data


class AsyncLicensedItemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLicensedItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLicensedItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLicensedItemsClient
        """
        return self._raw_client

    async def get_licensed_items(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageLicensedItemGet:
        """
        Get all licensed items

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageLicensedItemGet
            Successful Response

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
            await client.licensed_items.get_licensed_items()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_licensed_items(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def release_licensed_item(
        self,
        licensed_item_id: str,
        licensed_item_checkout_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LicensedItemCheckoutGet:
        """
        Release previously checked out licensed item

        Parameters
        ----------
        licensed_item_id : str

        licensed_item_checkout_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicensedItemCheckoutGet
            Successful Response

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
            await client.licensed_items.release_licensed_item(
                licensed_item_id="licensed_item_id",
                licensed_item_checkout_id="licensed_item_checkout_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.release_licensed_item(
            licensed_item_id, licensed_item_checkout_id, request_options=request_options
        )
        return _response.data
