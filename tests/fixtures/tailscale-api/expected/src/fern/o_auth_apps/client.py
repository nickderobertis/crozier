

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.allowed_node_attributes import AllowedNodeAttributes
from ..types.description import Description
from ..types.name import Name
from ..types.o_auth_app import OAuthApp
from ..types.redirect_ur_is import RedirectUrIs
from ..types.scopes import Scopes
from .raw_client import AsyncRawOAuthAppsClient, RawOAuthAppsClient
from .types.list_o_auth_apps_response import ListOAuthAppsResponse


OMIT = typing.cast(typing.Any, ...)


class OAuthAppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOAuthAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOAuthAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOAuthAppsClient
        """
        return self._raw_client

    def list_o_auth_apps(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListOAuthAppsResponse:
        """
        List all OAuth apps for a tailnet.

        OAuth Scope: `oauth_apps:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOAuthAppsResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_apps.list_o_auth_apps(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_o_auth_apps(tailnet, request_options=request_options)
        return _response.data

    def create_o_auth_app(
        self,
        tailnet: str,
        *,
        name: Name,
        redirect_ur_is: RedirectUrIs,
        scopes: Scopes,
        description: typing.Optional[Description] = OMIT,
        allowed_node_attributes: typing.Optional[AllowedNodeAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApp:
        """
        Create an OAuth app within a tailnet.

        The generated client secret is returned only in this response and cannot be retrieved later, so be sure to record it.

        OAuth Scope: `oauth_apps`.  If you include `allowedNodeAttributes` in the request body, you must also have `devices:posture_attributes`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        name : Name

        redirect_ur_is : RedirectUrIs

        scopes : Scopes

        description : typing.Optional[Description]

        allowed_node_attributes : typing.Optional[AllowedNodeAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApp
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_apps.create_o_auth_app(
            tailnet="example.com",
            name="my-oauth-app",
            redirect_ur_is=["https://example.com/oauth/callback"],
            scopes=["auth_keys:create"],
        )
        """
        _response = self._raw_client.create_o_auth_app(
            tailnet,
            name=name,
            redirect_ur_is=redirect_ur_is,
            scopes=scopes,
            description=description,
            allowed_node_attributes=allowed_node_attributes,
            request_options=request_options,
        )
        return _response.data

    def get_o_auth_app(
        self, tailnet: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OAuthApp:
        """
        Retrieve a specific OAuth app.

        OAuth Scope: `oauth_apps:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        app_id : str
            The ID of the OAuth app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApp
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_apps.get_o_auth_app(
            tailnet="example.com",
            app_id="a123456CNTRL",
        )
        """
        _response = self._raw_client.get_o_auth_app(tailnet, app_id, request_options=request_options)
        return _response.data

    def update_o_auth_app(
        self,
        tailnet: str,
        app_id: str,
        *,
        name: Name,
        redirect_ur_is: RedirectUrIs,
        scopes: Scopes,
        description: typing.Optional[Description] = OMIT,
        allowed_node_attributes: typing.Optional[AllowedNodeAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApp:
        """
        Update a specific OAuth app.

        The client secret is not regenerated and is not returned in this response.

        OAuth Scope: `oauth_apps`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        app_id : str
            The ID of the OAuth app.

        name : Name

        redirect_ur_is : RedirectUrIs

        scopes : Scopes

        description : typing.Optional[Description]

        allowed_node_attributes : typing.Optional[AllowedNodeAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApp
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_apps.update_o_auth_app(
            tailnet="example.com",
            app_id="a123456CNTRL",
            name="my-oauth-app",
            redirect_ur_is=["https://example.com/oauth/callback"],
            scopes=["auth_keys:create"],
        )
        """
        _response = self._raw_client.update_o_auth_app(
            tailnet,
            app_id,
            name=name,
            redirect_ur_is=redirect_ur_is,
            scopes=scopes,
            description=description,
            allowed_node_attributes=allowed_node_attributes,
            request_options=request_options,
        )
        return _response.data

    def delete_o_auth_app(
        self, tailnet: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific OAuth app.

        OAuth Scope: `oauth_apps`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        app_id : str
            The ID of the OAuth app.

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
        client.o_auth_apps.delete_o_auth_app(
            tailnet="example.com",
            app_id="a123456CNTRL",
        )
        """
        _response = self._raw_client.delete_o_auth_app(tailnet, app_id, request_options=request_options)
        return _response.data


class AsyncOAuthAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOAuthAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOAuthAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOAuthAppsClient
        """
        return self._raw_client

    async def list_o_auth_apps(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListOAuthAppsResponse:
        """
        List all OAuth apps for a tailnet.

        OAuth Scope: `oauth_apps:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOAuthAppsResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_apps.list_o_auth_apps(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_o_auth_apps(tailnet, request_options=request_options)
        return _response.data

    async def create_o_auth_app(
        self,
        tailnet: str,
        *,
        name: Name,
        redirect_ur_is: RedirectUrIs,
        scopes: Scopes,
        description: typing.Optional[Description] = OMIT,
        allowed_node_attributes: typing.Optional[AllowedNodeAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApp:
        """
        Create an OAuth app within a tailnet.

        The generated client secret is returned only in this response and cannot be retrieved later, so be sure to record it.

        OAuth Scope: `oauth_apps`.  If you include `allowedNodeAttributes` in the request body, you must also have `devices:posture_attributes`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        name : Name

        redirect_ur_is : RedirectUrIs

        scopes : Scopes

        description : typing.Optional[Description]

        allowed_node_attributes : typing.Optional[AllowedNodeAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApp
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_apps.create_o_auth_app(
                tailnet="example.com",
                name="my-oauth-app",
                redirect_ur_is=["https://example.com/oauth/callback"],
                scopes=["auth_keys:create"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_o_auth_app(
            tailnet,
            name=name,
            redirect_ur_is=redirect_ur_is,
            scopes=scopes,
            description=description,
            allowed_node_attributes=allowed_node_attributes,
            request_options=request_options,
        )
        return _response.data

    async def get_o_auth_app(
        self, tailnet: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OAuthApp:
        """
        Retrieve a specific OAuth app.

        OAuth Scope: `oauth_apps:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        app_id : str
            The ID of the OAuth app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApp
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_apps.get_o_auth_app(
                tailnet="example.com",
                app_id="a123456CNTRL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_o_auth_app(tailnet, app_id, request_options=request_options)
        return _response.data

    async def update_o_auth_app(
        self,
        tailnet: str,
        app_id: str,
        *,
        name: Name,
        redirect_ur_is: RedirectUrIs,
        scopes: Scopes,
        description: typing.Optional[Description] = OMIT,
        allowed_node_attributes: typing.Optional[AllowedNodeAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApp:
        """
        Update a specific OAuth app.

        The client secret is not regenerated and is not returned in this response.

        OAuth Scope: `oauth_apps`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        app_id : str
            The ID of the OAuth app.

        name : Name

        redirect_ur_is : RedirectUrIs

        scopes : Scopes

        description : typing.Optional[Description]

        allowed_node_attributes : typing.Optional[AllowedNodeAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApp
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_apps.update_o_auth_app(
                tailnet="example.com",
                app_id="a123456CNTRL",
                name="my-oauth-app",
                redirect_ur_is=["https://example.com/oauth/callback"],
                scopes=["auth_keys:create"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_o_auth_app(
            tailnet,
            app_id,
            name=name,
            redirect_ur_is=redirect_ur_is,
            scopes=scopes,
            description=description,
            allowed_node_attributes=allowed_node_attributes,
            request_options=request_options,
        )
        return _response.data

    async def delete_o_auth_app(
        self, tailnet: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific OAuth app.

        OAuth Scope: `oauth_apps`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        app_id : str
            The ID of the OAuth app.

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
            await client.o_auth_apps.delete_o_auth_app(
                tailnet="example.com",
                app_id="a123456CNTRL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_o_auth_app(tailnet, app_id, request_options=request_options)
        return _response.data
