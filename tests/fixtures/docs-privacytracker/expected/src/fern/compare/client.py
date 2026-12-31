

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCompareClient, RawCompareClient
from .types.get_api_compare_response import GetApiCompareResponse
from .types.get_api_related_apps_response import GetApiRelatedAppsResponse


class CompareClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCompareClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCompareClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCompareClient
        """
        return self._raw_client

    def compare_data_across_tracked_apps(
        self,
        *,
        app_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiCompareResponse:
        """
        Parameters
        ----------
        app_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Comma-separated app ids to compare.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiCompareResponse
            Side-by-side comparison payload.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.compare.compare_data_across_tracked_apps(
            app_ids=[1000000],
        )
        """
        _response = self._raw_client.compare_data_across_tracked_apps(app_ids=app_ids, request_options=request_options)
        return _response.data

    def related_app_suggestions(
        self, *, app_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiRelatedAppsResponse:
        """
        Parameters
        ----------
        app_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiRelatedAppsResponse
            Suggestions based on label overlap and category proximity.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.compare.related_app_suggestions(
            app_id=1000000,
        )
        """
        _response = self._raw_client.related_app_suggestions(app_id=app_id, request_options=request_options)
        return _response.data


class AsyncCompareClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCompareClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCompareClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCompareClient
        """
        return self._raw_client

    async def compare_data_across_tracked_apps(
        self,
        *,
        app_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiCompareResponse:
        """
        Parameters
        ----------
        app_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Comma-separated app ids to compare.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiCompareResponse
            Side-by-side comparison payload.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compare.compare_data_across_tracked_apps(
                app_ids=[1000000],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compare_data_across_tracked_apps(
            app_ids=app_ids, request_options=request_options
        )
        return _response.data

    async def related_app_suggestions(
        self, *, app_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiRelatedAppsResponse:
        """
        Parameters
        ----------
        app_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiRelatedAppsResponse
            Suggestions based on label overlap and category proximity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compare.related_app_suggestions(
                app_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.related_app_suggestions(app_id=app_id, request_options=request_options)
        return _response.data
