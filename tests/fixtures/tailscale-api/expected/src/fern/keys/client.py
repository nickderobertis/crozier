

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.key import Key
from ..types.key_capabilities import KeyCapabilities
from .raw_client import AsyncRawKeysClient, RawKeysClient
from .types.create_key_request_key_type import CreateKeyRequestKeyType
from .types.list_tailnet_keys_response import ListTailnetKeysResponse
from .types.set_key_request_key_type import SetKeyRequestKeyType


OMIT = typing.cast(typing.Any, ...)


class KeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKeysClient
        """
        return self._raw_client

    def list_tailnet_keys(
        self, tailnet: str, *, all_: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ListTailnetKeysResponse:
        """
        Returns a list of active auth keys, API access tokens and trust credentials.

        If the parameter {all} was not specified, the set of keys returned depends on the access token used to make the request:
        - If the API call is made with a user-owned API access token, this returns only the keys owned by that user.
        - If the API call is made with an access token derived from an OAuth client, this returns all OAuth clients for the tailnet.
        - If the API call is made with an access token derived from a federated identity, this returns all federated identities for the tailnet.

        OAuth Scope: `api_access_tokens:read` grants access to personal API access tokens.

        OAuth Scope: `auth_keys:read` grants access to machine auth keys.

        OAuth Scope: `oauth_keys:read` grants access to OAuth clients and OAuth tokens.

        OAuth Scope: `federated_keys:read` grants access to federated identities.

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

        all_ : bool
            If set to true, this will return all auth keys, API access tokens and OAuth clients for the tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTailnetKeysResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.list_tailnet_keys(
            tailnet="example.com",
            all_=True,
        )
        """
        _response = self._raw_client.list_tailnet_keys(tailnet, all_=all_, request_options=request_options)
        return _response.data

    def create_key(
        self,
        tailnet: str,
        *,
        key_type: typing.Optional[CreateKeyRequestKeyType] = OMIT,
        description: typing.Optional[str] = OMIT,
        capabilities: typing.Optional[KeyCapabilities] = OMIT,
        expiry_seconds: typing.Optional[int] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        issuer: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        audience: typing.Optional[str] = OMIT,
        custom_claim_rules: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Key:
        """
        Creates a new [auth key](https://tailscale.com/kb/1085/), or [trust credential](https://tailscale.com/kb/1623/) in the specified tailnet.
        Trust credentials include [OAuth clients](https://tailscale.com/kb/1215/) and [federated identities](https://tailscale.com/kb/1581/).
        The key will be associated with the user who owns the API access token used to make this call,
        or, if the call is made with an access token derived from an OAuth client or federated identity, the key will be owned by the tailnet.

        Returns a JSON object with the generated key.
        The key should be recorded and kept safe and secure because it wields the capabilities or scopes specified in the request.
        The identity of the key is embedded in the key itself and can be used to perform operations on the key (e.g., revoking it or retrieving information about it).
        The full key can no longer be retrieved after the initial response.

        OAuth Scope: `auth_keys` grants access to create machine auth keys.

        OAuth Scope: `oauth_keys` grants access to create OAuth clients.

        OAuth Scope: `federated_keys` grants access to created federated identities.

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

        key_type : typing.Optional[CreateKeyRequestKeyType]
            The type of key to create. Defaults to "auth" if omitted.

        description : typing.Optional[str]
            A short string specifying the purpose of the key. Can be a maximum of 50 alphanumeric characters. Hyphens and spaces are also allowed.

        capabilities : typing.Optional[KeyCapabilities]

        expiry_seconds : typing.Optional[int]
            Specifies the duration in seconds until the key expires. Defaults to 90 days if not supplied.

            Only applies to auth keys.

        scopes : typing.Optional[typing.Sequence[str]]
            A list of scopes to grant to the key. At least one scope is required for OAuth clients and federated identities.
            See [trust credentials scopes](https://tailscale.com/kb/1623/trust-credentials#scopes) for a list of available scopes.

            Only applies to OAuth clients and federated identities.

        tags : typing.Optional[typing.Sequence[str]]
            A list of tags associated to the trust credential. Auth keys created with this credential must have these exact tags, or tags owned by the credential's tags.
            Mandatory if the scopes include "devices:core" or "auth_keys".

            Only applies to OAuth clients and federated identities.

        issuer : typing.Optional[str]
            The issuer of the OIDC identity token used in the token exchange. Must be a valid and publicly reachable https:// URL.

            Only applies to federated identities.

        subject : typing.Optional[str]
            The pattern used when matching against the `sub` claim from an OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        audience : typing.Optional[str]
            The value used when matching against the `aud` claim from an OIDC identity token.

            Specifying the audience is optional as Tailscale will generate a secure audience at creation time by default.
            It is recommended to let Tailscale generate the audience unless the identity provider you are integrating with
            requires a specific audience format.

            Only applies to federated identities.

        custom_claim_rules : typing.Optional[typing.Dict[str, str]]
            A map of claim names to pattern strings used to match against arbitrary claims in the OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.create_key(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.create_key(
            tailnet,
            key_type=key_type,
            description=description,
            capabilities=capabilities,
            expiry_seconds=expiry_seconds,
            scopes=scopes,
            tags=tags,
            issuer=issuer,
            subject=subject,
            audience=audience,
            custom_claim_rules=custom_claim_rules,
            request_options=request_options,
        )
        return _response.data

    def get_key(self, tailnet: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Key:
        """
        Returns a JSON object with information about a specific api access token, OAuth client, federated identity, or auth key, such as its creation and expiration dates and its capabilities.

        OAuth Scope: `api_access_tokens:read` grants access to personal API access tokens.

        OAuth Scope: `auth_keys:read` grants access to machine auth keys.

        OAuth Scope: `oauth_keys:read` grants access to OAuth clients and OAuth tokens.

        OAuth Scope: `federated_keys:read` grants access to federated identities.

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

        key_id : str
            The id of the key.
            The key ID can be found in the [admin console](https://login.tailscale.com/admin/settings/keys).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation.

            Response for a revoked (deleted) or expired key will have an `invalid` field set to true.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.get_key(
            tailnet="example.com",
            key_id="k123456CNTRL",
        )
        """
        _response = self._raw_client.get_key(tailnet, key_id, request_options=request_options)
        return _response.data

    def set_key(
        self,
        tailnet: str,
        key_id: str,
        *,
        key_type: typing.Optional[SetKeyRequestKeyType] = OMIT,
        description: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        issuer: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        audience: typing.Optional[str] = OMIT,
        custom_claim_rules: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Key:
        """
        Set the configuration for an existing OAuth client or federated identity.

        OAuth Scope: `oauth_keys` grants access to OAuth clients.

        OAuth Scope: `federated_keys` grants access to federated identities.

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

        key_id : str
            The id of the key.
            The key ID can be found in the [admin console](https://login.tailscale.com/admin/settings/keys).

        key_type : typing.Optional[SetKeyRequestKeyType]
            The type of the key being updated.

        description : typing.Optional[str]
            A short string specifying the purpose of the key. Can be a maximum of 50 alphanumeric characters. Hyphens and spaces are also allowed.

        scopes : typing.Optional[typing.Sequence[str]]
            A list of scopes to grant to the key. At least one scope is required.
            See [trust credentials scopes](https://tailscale.com/kb/1623/trust-credentials#scopes) for a list of available scopes.

        tags : typing.Optional[typing.Sequence[str]]
            A list of tags associated to the trust credential. Auth keys created with this credential must have these exact tags, or tags owned by the credential's tags.
            Mandatory if the scopes include "devices:core" or "auth_keys".

        issuer : typing.Optional[str]
            The issuer of the OIDC identity token used in the token exchange. Must be a valid https:// URL.

            Only applies to federated identities.

        subject : typing.Optional[str]
            The pattern used when matching against the `sub` claim from an OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        audience : typing.Optional[str]
            The value used when matching against the `aud` claim from an OIDC identity token.

            Only applies to federated identities.

        custom_claim_rules : typing.Optional[typing.Dict[str, str]]
            A map of claim names to pattern strings used to match against arbitrary claims in the OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.set_key(
            tailnet="example.com",
            key_id="k123456CNTRL",
        )
        """
        _response = self._raw_client.set_key(
            tailnet,
            key_id,
            key_type=key_type,
            description=description,
            scopes=scopes,
            tags=tags,
            issuer=issuer,
            subject=subject,
            audience=audience,
            custom_claim_rules=custom_claim_rules,
            request_options=request_options,
        )
        return _response.data

    def delete_key(self, tailnet: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a specific api access token or auth key.

        OAuth Scope: `api_access_tokens` grants access to personal API access tokens.

        OAuth Scope: `auth_keys` grants access to machine auth keys.

        OAuth Scope: `oauth_keys` grants access to OAuth clients and OAuth tokens.

        OAuth Scope: `federated_keys` grants access to federated identities.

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

        key_id : str
            The id of the key.
            The key ID can be found in the [admin console](https://login.tailscale.com/admin/settings/keys).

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
        client.keys.delete_key(
            tailnet="example.com",
            key_id="k123456CNTRL",
        )
        """
        _response = self._raw_client.delete_key(tailnet, key_id, request_options=request_options)
        return _response.data


class AsyncKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKeysClient
        """
        return self._raw_client

    async def list_tailnet_keys(
        self, tailnet: str, *, all_: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ListTailnetKeysResponse:
        """
        Returns a list of active auth keys, API access tokens and trust credentials.

        If the parameter {all} was not specified, the set of keys returned depends on the access token used to make the request:
        - If the API call is made with a user-owned API access token, this returns only the keys owned by that user.
        - If the API call is made with an access token derived from an OAuth client, this returns all OAuth clients for the tailnet.
        - If the API call is made with an access token derived from a federated identity, this returns all federated identities for the tailnet.

        OAuth Scope: `api_access_tokens:read` grants access to personal API access tokens.

        OAuth Scope: `auth_keys:read` grants access to machine auth keys.

        OAuth Scope: `oauth_keys:read` grants access to OAuth clients and OAuth tokens.

        OAuth Scope: `federated_keys:read` grants access to federated identities.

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

        all_ : bool
            If set to true, this will return all auth keys, API access tokens and OAuth clients for the tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTailnetKeysResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.list_tailnet_keys(
                tailnet="example.com",
                all_=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tailnet_keys(tailnet, all_=all_, request_options=request_options)
        return _response.data

    async def create_key(
        self,
        tailnet: str,
        *,
        key_type: typing.Optional[CreateKeyRequestKeyType] = OMIT,
        description: typing.Optional[str] = OMIT,
        capabilities: typing.Optional[KeyCapabilities] = OMIT,
        expiry_seconds: typing.Optional[int] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        issuer: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        audience: typing.Optional[str] = OMIT,
        custom_claim_rules: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Key:
        """
        Creates a new [auth key](https://tailscale.com/kb/1085/), or [trust credential](https://tailscale.com/kb/1623/) in the specified tailnet.
        Trust credentials include [OAuth clients](https://tailscale.com/kb/1215/) and [federated identities](https://tailscale.com/kb/1581/).
        The key will be associated with the user who owns the API access token used to make this call,
        or, if the call is made with an access token derived from an OAuth client or federated identity, the key will be owned by the tailnet.

        Returns a JSON object with the generated key.
        The key should be recorded and kept safe and secure because it wields the capabilities or scopes specified in the request.
        The identity of the key is embedded in the key itself and can be used to perform operations on the key (e.g., revoking it or retrieving information about it).
        The full key can no longer be retrieved after the initial response.

        OAuth Scope: `auth_keys` grants access to create machine auth keys.

        OAuth Scope: `oauth_keys` grants access to create OAuth clients.

        OAuth Scope: `federated_keys` grants access to created federated identities.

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

        key_type : typing.Optional[CreateKeyRequestKeyType]
            The type of key to create. Defaults to "auth" if omitted.

        description : typing.Optional[str]
            A short string specifying the purpose of the key. Can be a maximum of 50 alphanumeric characters. Hyphens and spaces are also allowed.

        capabilities : typing.Optional[KeyCapabilities]

        expiry_seconds : typing.Optional[int]
            Specifies the duration in seconds until the key expires. Defaults to 90 days if not supplied.

            Only applies to auth keys.

        scopes : typing.Optional[typing.Sequence[str]]
            A list of scopes to grant to the key. At least one scope is required for OAuth clients and federated identities.
            See [trust credentials scopes](https://tailscale.com/kb/1623/trust-credentials#scopes) for a list of available scopes.

            Only applies to OAuth clients and federated identities.

        tags : typing.Optional[typing.Sequence[str]]
            A list of tags associated to the trust credential. Auth keys created with this credential must have these exact tags, or tags owned by the credential's tags.
            Mandatory if the scopes include "devices:core" or "auth_keys".

            Only applies to OAuth clients and federated identities.

        issuer : typing.Optional[str]
            The issuer of the OIDC identity token used in the token exchange. Must be a valid and publicly reachable https:// URL.

            Only applies to federated identities.

        subject : typing.Optional[str]
            The pattern used when matching against the `sub` claim from an OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        audience : typing.Optional[str]
            The value used when matching against the `aud` claim from an OIDC identity token.

            Specifying the audience is optional as Tailscale will generate a secure audience at creation time by default.
            It is recommended to let Tailscale generate the audience unless the identity provider you are integrating with
            requires a specific audience format.

            Only applies to federated identities.

        custom_claim_rules : typing.Optional[typing.Dict[str, str]]
            A map of claim names to pattern strings used to match against arbitrary claims in the OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.create_key(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_key(
            tailnet,
            key_type=key_type,
            description=description,
            capabilities=capabilities,
            expiry_seconds=expiry_seconds,
            scopes=scopes,
            tags=tags,
            issuer=issuer,
            subject=subject,
            audience=audience,
            custom_claim_rules=custom_claim_rules,
            request_options=request_options,
        )
        return _response.data

    async def get_key(
        self, tailnet: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Key:
        """
        Returns a JSON object with information about a specific api access token, OAuth client, federated identity, or auth key, such as its creation and expiration dates and its capabilities.

        OAuth Scope: `api_access_tokens:read` grants access to personal API access tokens.

        OAuth Scope: `auth_keys:read` grants access to machine auth keys.

        OAuth Scope: `oauth_keys:read` grants access to OAuth clients and OAuth tokens.

        OAuth Scope: `federated_keys:read` grants access to federated identities.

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

        key_id : str
            The id of the key.
            The key ID can be found in the [admin console](https://login.tailscale.com/admin/settings/keys).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation.

            Response for a revoked (deleted) or expired key will have an `invalid` field set to true.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.get_key(
                tailnet="example.com",
                key_id="k123456CNTRL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_key(tailnet, key_id, request_options=request_options)
        return _response.data

    async def set_key(
        self,
        tailnet: str,
        key_id: str,
        *,
        key_type: typing.Optional[SetKeyRequestKeyType] = OMIT,
        description: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        issuer: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        audience: typing.Optional[str] = OMIT,
        custom_claim_rules: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Key:
        """
        Set the configuration for an existing OAuth client or federated identity.

        OAuth Scope: `oauth_keys` grants access to OAuth clients.

        OAuth Scope: `federated_keys` grants access to federated identities.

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

        key_id : str
            The id of the key.
            The key ID can be found in the [admin console](https://login.tailscale.com/admin/settings/keys).

        key_type : typing.Optional[SetKeyRequestKeyType]
            The type of the key being updated.

        description : typing.Optional[str]
            A short string specifying the purpose of the key. Can be a maximum of 50 alphanumeric characters. Hyphens and spaces are also allowed.

        scopes : typing.Optional[typing.Sequence[str]]
            A list of scopes to grant to the key. At least one scope is required.
            See [trust credentials scopes](https://tailscale.com/kb/1623/trust-credentials#scopes) for a list of available scopes.

        tags : typing.Optional[typing.Sequence[str]]
            A list of tags associated to the trust credential. Auth keys created with this credential must have these exact tags, or tags owned by the credential's tags.
            Mandatory if the scopes include "devices:core" or "auth_keys".

        issuer : typing.Optional[str]
            The issuer of the OIDC identity token used in the token exchange. Must be a valid https:// URL.

            Only applies to federated identities.

        subject : typing.Optional[str]
            The pattern used when matching against the `sub` claim from an OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        audience : typing.Optional[str]
            The value used when matching against the `aud` claim from an OIDC identity token.

            Only applies to federated identities.

        custom_claim_rules : typing.Optional[typing.Dict[str, str]]
            A map of claim names to pattern strings used to match against arbitrary claims in the OIDC identity token.
            Patterns can include `*` characters to match against any character.

            Only applies to federated identities.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.set_key(
                tailnet="example.com",
                key_id="k123456CNTRL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_key(
            tailnet,
            key_id,
            key_type=key_type,
            description=description,
            scopes=scopes,
            tags=tags,
            issuer=issuer,
            subject=subject,
            audience=audience,
            custom_claim_rules=custom_claim_rules,
            request_options=request_options,
        )
        return _response.data

    async def delete_key(
        self, tailnet: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a specific api access token or auth key.

        OAuth Scope: `api_access_tokens` grants access to personal API access tokens.

        OAuth Scope: `auth_keys` grants access to machine auth keys.

        OAuth Scope: `oauth_keys` grants access to OAuth clients and OAuth tokens.

        OAuth Scope: `federated_keys` grants access to federated identities.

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

        key_id : str
            The id of the key.
            The key ID can be found in the [admin console](https://login.tailscale.com/admin/settings/keys).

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
            await client.keys.delete_key(
                tailnet="example.com",
                key_id="k123456CNTRL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_key(tailnet, key_id, request_options=request_options)
        return _response.data
