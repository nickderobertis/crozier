

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.secrets_engine_config_response import SecretsEngineConfigResponse
from .raw_client import AsyncRawMountsClient, RawMountsClient


OMIT = typing.cast(typing.Any, ...)


class MountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMountsClient
        """
        return self._raw_client

    def read_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecretsEngineConfigResponse:
        """
        Returns the configuration of a specific secret engine

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretsEngineConfigResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.mounts.read_secrets_engine(
            path="path",
        )
        """
        _response = self._raw_client.read_secrets_engine(path, request_options=request_options)
        return _response.data

    def enable_secrets_engine(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        external_entropy_access: typing.Optional[bool] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        plugin_name: typing.Optional[str] = OMIT,
        plugin_version: typing.Optional[str] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Enable a new secrets engine at the given path.

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as `default_lease_ttl` and `max_lease_ttl`.

        description : typing.Optional[str]
            User-friendly description for this mount.

        external_entropy_access : typing.Optional[bool]
            Whether to give the mount access to Vault's external entropy.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        plugin_name : typing.Optional[str]
            Name of the plugin to mount based from the name registered in the plugin catalog.

        plugin_version : typing.Optional[str]
            The semantic version of the plugin to use, or image tag if `oci_image` is provided.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "passthrough"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.mounts.enable_secrets_engine(
            path="path",
        )
        """
        _response = self._raw_client.enable_secrets_engine(
            path,
            config=config,
            description=description,
            external_entropy_access=external_entropy_access,
            local=local,
            options=options,
            plugin_name=plugin_name,
            plugin_version=plugin_version,
            seal_wrap=seal_wrap,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def disable_secrets_engine(self, path: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        disables the mount point specified in the URL

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.mounts.disable_secrets_engine(
            path="path",
        )
        """
        _response = self._raw_client.disable_secrets_engine(path, request_options=request_options)
        return _response.data


class AsyncMountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMountsClient
        """
        return self._raw_client

    async def read_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecretsEngineConfigResponse:
        """
        Returns the configuration of a specific secret engine

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretsEngineConfigResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.mounts.read_secrets_engine(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_secrets_engine(path, request_options=request_options)
        return _response.data

    async def enable_secrets_engine(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        external_entropy_access: typing.Optional[bool] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        plugin_name: typing.Optional[str] = OMIT,
        plugin_version: typing.Optional[str] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Enable a new secrets engine at the given path.

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as `default_lease_ttl` and `max_lease_ttl`.

        description : typing.Optional[str]
            User-friendly description for this mount.

        external_entropy_access : typing.Optional[bool]
            Whether to give the mount access to Vault's external entropy.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        plugin_name : typing.Optional[str]
            Name of the plugin to mount based from the name registered in the plugin catalog.

        plugin_version : typing.Optional[str]
            The semantic version of the plugin to use, or image tag if `oci_image` is provided.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "passthrough"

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
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.mounts.enable_secrets_engine(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_secrets_engine(
            path,
            config=config,
            description=description,
            external_entropy_access=external_entropy_access,
            local=local,
            options=options,
            plugin_name=plugin_name,
            plugin_version=plugin_version,
            seal_wrap=seal_wrap,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def disable_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        disables the mount point specified in the URL

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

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
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.mounts.disable_secrets_engine(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_secrets_engine(path, request_options=request_options)
        return _response.data
