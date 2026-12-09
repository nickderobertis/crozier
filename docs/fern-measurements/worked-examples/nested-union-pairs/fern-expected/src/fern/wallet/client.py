

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWalletClient, RawWalletClient
from .types.boxes_request_target_assets_item_item import BoxesRequestTargetAssetsItemItem


OMIT = typing.cast(typing.Any, ...)


class WalletClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWalletClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWalletClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWalletClient
        """
        return self._raw_client

    def collect_boxes(
        self,
        *,
        target_assets: typing.Sequence[typing.Sequence[BoxesRequestTargetAssetsItemItem]],
        target_balance: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        target_assets : typing.Sequence[typing.Sequence[BoxesRequestTargetAssetsItemItem]]

        target_balance : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.wallet.collect_boxes(
            target_assets=[["targetAssets"]],
            target_balance=1,
        )
        """
        _response = self._raw_client.collect_boxes(
            target_assets=target_assets, target_balance=target_balance, request_options=request_options
        )
        return _response.data


class AsyncWalletClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWalletClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWalletClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWalletClient
        """
        return self._raw_client

    async def collect_boxes(
        self,
        *,
        target_assets: typing.Sequence[typing.Sequence[BoxesRequestTargetAssetsItemItem]],
        target_balance: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        target_assets : typing.Sequence[typing.Sequence[BoxesRequestTargetAssetsItemItem]]

        target_balance : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.wallet.collect_boxes(
                target_assets=[["targetAssets"]],
                target_balance=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.collect_boxes(
            target_assets=target_assets, target_balance=target_balance, request_options=request_options
        )
        return _response.data
