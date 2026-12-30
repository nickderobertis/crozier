

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.logout_deliveries_response import LogoutDeliveriesResponse
from ..types.model_profile_write_request import ModelProfileWriteRequest
from ..types.oidc_client_list_response import OidcClientListResponse
from ..types.oidc_client_response import OidcClientResponse
from ..types.oidc_client_secret_response import OidcClientSecretResponse
from .raw_client import AsyncRawOidcClientsClient, RawOidcClientsClient
from .types.oidc_client_create_request_scopes_item import OidcClientCreateRequestScopesItem
from .types.oidc_client_create_request_type import OidcClientCreateRequestType
from .types.oidc_client_update_request_scopes_item import OidcClientUpdateRequestScopesItem


OMIT = typing.cast(typing.Any, ...)


class OidcClientsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOidcClientsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOidcClientsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOidcClientsClient
        """
        return self._raw_client

    def ankole_web_oidc_client_controller_show(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientResponse
            OIDC Client

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_show(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_show(id, request_options=request_options)
        return _response.data

    def ankole_web_oidc_client_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientResponse
            Deleted OIDC Client

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_delete(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_delete(id, request_options=request_options)
        return _response.data

    def ankole_web_oidc_client_controller_update(
        self,
        id: str,
        *,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_models: typing.Optional[typing.Dict[str, ModelProfileWriteRequest]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        scopes: typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OidcClientResponse:
        """
        Parameters
        ----------
        id : str


        allow_insecure_local_logout : typing.Optional[bool]

        allowed_group_ids : typing.Optional[typing.Sequence[str]]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        allowed_models : typing.Optional[typing.Dict[str, ModelProfileWriteRequest]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        enabled : typing.Optional[bool]

        name : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        redirect_uris : typing.Optional[typing.Sequence[str]]

        scopes : typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientResponse
            OIDC Client

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_update(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_update(
            id,
            allow_insecure_local_logout=allow_insecure_local_logout,
            allowed_group_ids=allowed_group_ids,
            allowed_identity_provider_ids=allowed_identity_provider_ids,
            allowed_models=allowed_models,
            backchannel_logout_session_required=backchannel_logout_session_required,
            backchannel_logout_uri=backchannel_logout_uri,
            enabled=enabled,
            name=name,
            post_logout_redirect_uris=post_logout_redirect_uris,
            redirect_uris=redirect_uris,
            scopes=scopes,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_oidc_client_controller_rotate_secret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientSecretResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientSecretResponse
            OIDC Client and one-time secret

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_rotate_secret(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_rotate_secret(
            id, request_options=request_options
        )
        return _response.data

    def ankole_web_oidc_client_controller_logout_deliveries(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogoutDeliveriesResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutDeliveriesResponse
            Logout deliveries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_logout_deliveries(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_logout_deliveries(
            id, request_options=request_options
        )
        return _response.data

    def ankole_web_oidc_client_controller_retry_logout(
        self, id: str, delivery_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogoutDeliveriesResponse:
        """
        Parameters
        ----------
        id : str


        delivery_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutDeliveriesResponse
            Logout deliveries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_retry_logout(
            id="id",
            delivery_id="delivery_id",
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_retry_logout(
            id, delivery_id, request_options=request_options
        )
        return _response.data

    def ankole_web_oidc_client_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientListResponse
            OIDC Clients

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_index()
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_oidc_client_controller_create(
        self,
        *,
        allowed_group_ids: typing.Sequence[str],
        allowed_models: typing.Dict[str, ModelProfileWriteRequest],
        enabled: bool,
        name: str,
        redirect_uris: typing.Sequence[str],
        scopes: typing.Sequence[OidcClientCreateRequestScopesItem],
        type: OidcClientCreateRequestType,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OidcClientSecretResponse:
        """
        Parameters
        ----------
        allowed_group_ids : typing.Sequence[str]

        allowed_models : typing.Dict[str, ModelProfileWriteRequest]

        enabled : bool

        name : str

        redirect_uris : typing.Sequence[str]

        scopes : typing.Sequence[OidcClientCreateRequestScopesItem]

        type : OidcClientCreateRequestType

        allow_insecure_local_logout : typing.Optional[bool]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientSecretResponse
            OIDC Client and one-time secret

        Examples
        --------
        from fern.oidc_clients import (
            OidcClientCreateRequestScopesItem,
            OidcClientCreateRequestType,
        )

        from fern import FernApi, ModelProfileWriteRequest

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oidc_clients.ankole_web_oidc_client_controller_create(
            allowed_group_ids=["allowed_group_ids"],
            allowed_models={"key": ModelProfileWriteRequest()},
            enabled=True,
            name="name",
            redirect_uris=["redirect_uris"],
            scopes=[OidcClientCreateRequestScopesItem.OPENID],
            type=OidcClientCreateRequestType.PUBLIC,
        )
        """
        _response = self._raw_client.ankole_web_oidc_client_controller_create(
            allowed_group_ids=allowed_group_ids,
            allowed_models=allowed_models,
            enabled=enabled,
            name=name,
            redirect_uris=redirect_uris,
            scopes=scopes,
            type=type,
            allow_insecure_local_logout=allow_insecure_local_logout,
            allowed_identity_provider_ids=allowed_identity_provider_ids,
            backchannel_logout_session_required=backchannel_logout_session_required,
            backchannel_logout_uri=backchannel_logout_uri,
            post_logout_redirect_uris=post_logout_redirect_uris,
            request_options=request_options,
        )
        return _response.data


class AsyncOidcClientsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOidcClientsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOidcClientsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOidcClientsClient
        """
        return self._raw_client

    async def ankole_web_oidc_client_controller_show(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientResponse
            OIDC Client

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_show(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_show(id, request_options=request_options)
        return _response.data

    async def ankole_web_oidc_client_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientResponse
            Deleted OIDC Client

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_delete(id, request_options=request_options)
        return _response.data

    async def ankole_web_oidc_client_controller_update(
        self,
        id: str,
        *,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_models: typing.Optional[typing.Dict[str, ModelProfileWriteRequest]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        scopes: typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OidcClientResponse:
        """
        Parameters
        ----------
        id : str


        allow_insecure_local_logout : typing.Optional[bool]

        allowed_group_ids : typing.Optional[typing.Sequence[str]]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        allowed_models : typing.Optional[typing.Dict[str, ModelProfileWriteRequest]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        enabled : typing.Optional[bool]

        name : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        redirect_uris : typing.Optional[typing.Sequence[str]]

        scopes : typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientResponse
            OIDC Client

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_update(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_update(
            id,
            allow_insecure_local_logout=allow_insecure_local_logout,
            allowed_group_ids=allowed_group_ids,
            allowed_identity_provider_ids=allowed_identity_provider_ids,
            allowed_models=allowed_models,
            backchannel_logout_session_required=backchannel_logout_session_required,
            backchannel_logout_uri=backchannel_logout_uri,
            enabled=enabled,
            name=name,
            post_logout_redirect_uris=post_logout_redirect_uris,
            redirect_uris=redirect_uris,
            scopes=scopes,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_oidc_client_controller_rotate_secret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientSecretResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientSecretResponse
            OIDC Client and one-time secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_rotate_secret(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_rotate_secret(
            id, request_options=request_options
        )
        return _response.data

    async def ankole_web_oidc_client_controller_logout_deliveries(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogoutDeliveriesResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutDeliveriesResponse
            Logout deliveries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_logout_deliveries(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_logout_deliveries(
            id, request_options=request_options
        )
        return _response.data

    async def ankole_web_oidc_client_controller_retry_logout(
        self, id: str, delivery_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogoutDeliveriesResponse:
        """
        Parameters
        ----------
        id : str


        delivery_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutDeliveriesResponse
            Logout deliveries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_retry_logout(
                id="id",
                delivery_id="delivery_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_retry_logout(
            id, delivery_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_oidc_client_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcClientListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientListResponse
            OIDC Clients

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_index(request_options=request_options)
        return _response.data

    async def ankole_web_oidc_client_controller_create(
        self,
        *,
        allowed_group_ids: typing.Sequence[str],
        allowed_models: typing.Dict[str, ModelProfileWriteRequest],
        enabled: bool,
        name: str,
        redirect_uris: typing.Sequence[str],
        scopes: typing.Sequence[OidcClientCreateRequestScopesItem],
        type: OidcClientCreateRequestType,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OidcClientSecretResponse:
        """
        Parameters
        ----------
        allowed_group_ids : typing.Sequence[str]

        allowed_models : typing.Dict[str, ModelProfileWriteRequest]

        enabled : bool

        name : str

        redirect_uris : typing.Sequence[str]

        scopes : typing.Sequence[OidcClientCreateRequestScopesItem]

        type : OidcClientCreateRequestType

        allow_insecure_local_logout : typing.Optional[bool]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcClientSecretResponse
            OIDC Client and one-time secret

        Examples
        --------
        import asyncio

        from fern.oidc_clients import (
            OidcClientCreateRequestScopesItem,
            OidcClientCreateRequestType,
        )

        from fern import AsyncFernApi, ModelProfileWriteRequest

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oidc_clients.ankole_web_oidc_client_controller_create(
                allowed_group_ids=["allowed_group_ids"],
                allowed_models={"key": ModelProfileWriteRequest()},
                enabled=True,
                name="name",
                redirect_uris=["redirect_uris"],
                scopes=[OidcClientCreateRequestScopesItem.OPENID],
                type=OidcClientCreateRequestType.PUBLIC,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_oidc_client_controller_create(
            allowed_group_ids=allowed_group_ids,
            allowed_models=allowed_models,
            enabled=enabled,
            name=name,
            redirect_uris=redirect_uris,
            scopes=scopes,
            type=type,
            allow_insecure_local_logout=allow_insecure_local_logout,
            allowed_identity_provider_ids=allowed_identity_provider_ids,
            backchannel_logout_session_required=backchannel_logout_session_required,
            backchannel_logout_uri=backchannel_logout_uri,
            post_logout_redirect_uris=post_logout_redirect_uris,
            request_options=request_options,
        )
        return _response.data
