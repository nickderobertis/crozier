

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.directory_access_response import DirectoryAccessResponse
from ..types.identity_provider_adapter_list_response import IdentityProviderAdapterListResponse
from ..types.identity_provider_list_response import IdentityProviderListResponse
from ..types.identity_provider_response import IdentityProviderResponse
from ..types.identity_provider_sync_run_response import IdentityProviderSyncRunResponse
from ..types.json_value import JsonValue
from .raw_client import AsyncRawIdentityProvidersClient, RawIdentityProvidersClient
from .types.directory_event_review_request_action import DirectoryEventReviewRequestAction


OMIT = typing.cast(typing.Any, ...)


class IdentityProvidersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIdentityProvidersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIdentityProvidersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIdentityProvidersClient
        """
        return self._raw_client

    def ankole_web_identity_provider_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityProviderListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderListResponse
            Identity providers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_identity_provider_controller_index()
        """
        _response = self._raw_client.ankole_web_identity_provider_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_directory_access_controller_approve(
        self,
        provider_id: str,
        *,
        confirm_removals: bool,
        reason: str,
        snapshot_fingerprint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryAccessResponse:
        """
        Parameters
        ----------
        provider_id : str


        confirm_removals : bool

        reason : str

        snapshot_fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DirectoryAccessResponse
            Directory evidence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_directory_access_controller_approve(
            provider_id="provider_id",
            confirm_removals=True,
            reason="reason",
            snapshot_fingerprint="snapshot_fingerprint",
        )
        """
        _response = self._raw_client.ankole_web_directory_access_controller_approve(
            provider_id,
            confirm_removals=confirm_removals,
            reason=reason,
            snapshot_fingerprint=snapshot_fingerprint,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_identity_provider_controller_put_provider(
        self,
        provider_id: str,
        *,
        adapter_id: str,
        config: typing.Optional[JsonValue] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdentityProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        adapter_id : str

        config : typing.Optional[JsonValue]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderResponse
            Identity provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_identity_provider_controller_put_provider(
            provider_id="provider_id",
            adapter_id="adapter_id",
        )
        """
        _response = self._raw_client.ankole_web_identity_provider_controller_put_provider(
            provider_id, adapter_id=adapter_id, config=config, enabled=enabled, request_options=request_options
        )
        return _response.data

    def ankole_web_identity_provider_controller_adapters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityProviderAdapterListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderAdapterListResponse
            Identity-provider adapters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_identity_provider_controller_adapters()
        """
        _response = self._raw_client.ankole_web_identity_provider_controller_adapters(request_options=request_options)
        return _response.data

    def ankole_web_identity_provider_controller_run_sync(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityProviderSyncRunResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderSyncRunResponse
            Identity-provider sync run

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_identity_provider_controller_run_sync(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_identity_provider_controller_run_sync(
            provider_id, request_options=request_options
        )
        return _response.data

    def ankole_web_directory_access_controller_review_event(
        self,
        provider_id: str,
        event_id: str,
        *,
        action: DirectoryEventReviewRequestAction,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryAccessResponse:
        """
        Parameters
        ----------
        provider_id : str


        event_id : str


        action : DirectoryEventReviewRequestAction

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DirectoryAccessResponse
            Directory evidence

        Examples
        --------
        from fern.identity_providers import DirectoryEventReviewRequestAction

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_directory_access_controller_review_event(
            provider_id="provider_id",
            event_id="event_id",
            action=DirectoryEventReviewRequestAction.RETRY,
            reason="reason",
        )
        """
        _response = self._raw_client.ankole_web_directory_access_controller_review_event(
            provider_id, event_id, action=action, reason=reason, request_options=request_options
        )
        return _response.data

    def ankole_web_directory_access_controller_show(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DirectoryAccessResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DirectoryAccessResponse
            Directory evidence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_providers.ankole_web_directory_access_controller_show(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_directory_access_controller_show(
            provider_id, request_options=request_options
        )
        return _response.data


class AsyncIdentityProvidersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIdentityProvidersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIdentityProvidersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIdentityProvidersClient
        """
        return self._raw_client

    async def ankole_web_identity_provider_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityProviderListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderListResponse
            Identity providers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_identity_provider_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_provider_controller_index(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_directory_access_controller_approve(
        self,
        provider_id: str,
        *,
        confirm_removals: bool,
        reason: str,
        snapshot_fingerprint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryAccessResponse:
        """
        Parameters
        ----------
        provider_id : str


        confirm_removals : bool

        reason : str

        snapshot_fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DirectoryAccessResponse
            Directory evidence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_directory_access_controller_approve(
                provider_id="provider_id",
                confirm_removals=True,
                reason="reason",
                snapshot_fingerprint="snapshot_fingerprint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_directory_access_controller_approve(
            provider_id,
            confirm_removals=confirm_removals,
            reason=reason,
            snapshot_fingerprint=snapshot_fingerprint,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_identity_provider_controller_put_provider(
        self,
        provider_id: str,
        *,
        adapter_id: str,
        config: typing.Optional[JsonValue] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdentityProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        adapter_id : str

        config : typing.Optional[JsonValue]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderResponse
            Identity provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_identity_provider_controller_put_provider(
                provider_id="provider_id",
                adapter_id="adapter_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_provider_controller_put_provider(
            provider_id, adapter_id=adapter_id, config=config, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def ankole_web_identity_provider_controller_adapters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityProviderAdapterListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderAdapterListResponse
            Identity-provider adapters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_identity_provider_controller_adapters()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_provider_controller_adapters(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_identity_provider_controller_run_sync(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityProviderSyncRunResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityProviderSyncRunResponse
            Identity-provider sync run

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_identity_provider_controller_run_sync(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_provider_controller_run_sync(
            provider_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_directory_access_controller_review_event(
        self,
        provider_id: str,
        event_id: str,
        *,
        action: DirectoryEventReviewRequestAction,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryAccessResponse:
        """
        Parameters
        ----------
        provider_id : str


        event_id : str


        action : DirectoryEventReviewRequestAction

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DirectoryAccessResponse
            Directory evidence

        Examples
        --------
        import asyncio

        from fern.identity_providers import DirectoryEventReviewRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_directory_access_controller_review_event(
                provider_id="provider_id",
                event_id="event_id",
                action=DirectoryEventReviewRequestAction.RETRY,
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_directory_access_controller_review_event(
            provider_id, event_id, action=action, reason=reason, request_options=request_options
        )
        return _response.data

    async def ankole_web_directory_access_controller_show(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DirectoryAccessResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DirectoryAccessResponse
            Directory evidence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_providers.ankole_web_directory_access_controller_show(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_directory_access_controller_show(
            provider_id, request_options=request_options
        )
        return _response.data
