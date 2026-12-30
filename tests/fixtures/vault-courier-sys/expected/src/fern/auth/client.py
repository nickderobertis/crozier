

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.read_auth_method_response import ReadAuthMethodResponse
from .raw_client import AsyncRawAuthClient, RawAuthClient


OMIT = typing.cast(typing.Any, ...)


class AuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthClient
        """
        return self._raw_client

    def read_method(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReadAuthMethodResponse:
        """
        This endpoints returns the configuration of the auth method at the given path. This endpoint requires `sudo` capability on the final path, but the same functionality can be achieved without sudo via `sys/mounts/auth/[auth-path]`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadAuthMethodResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.auth.read_method(
            path="path",
        )
        """
        _response = self._raw_client.read_method(path, request_options=request_options)
        return _response.data

    def enable_method(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        After enabling, the auth method can be accessed and configured via the auth path specified as part of the URL. This auth path will be nested under the auth prefix.

        For example, enable the "foo" auth method will make it accessible at `/auth/foo`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as plugin_name.

        description : typing.Optional[str]
            User-friendly description for this credential backend.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "userpass"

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
        client.auth.enable_method(
            path="path",
        )
        """
        _response = self._raw_client.enable_method(
            path,
            config=config,
            description=description,
            local=local,
            options=options,
            seal_wrap=seal_wrap,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def disable_method(self, path: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This endpoint disables the auth method at the given auth path. This endpoint requires sudo capability in addition to any path-specific capabilities.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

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
        client.auth.disable_method(
            path="path",
        )
        """
        _response = self._raw_client.disable_method(path, request_options=request_options)
        return _response.data


class AsyncAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthClient
        """
        return self._raw_client

    async def read_method(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReadAuthMethodResponse:
        """
        This endpoints returns the configuration of the auth method at the given path. This endpoint requires `sudo` capability on the final path, but the same functionality can be achieved without sudo via `sys/mounts/auth/[auth-path]`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadAuthMethodResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.auth.read_method(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_method(path, request_options=request_options)
        return _response.data

    async def enable_method(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        After enabling, the auth method can be accessed and configured via the auth path specified as part of the URL. This auth path will be nested under the auth prefix.

        For example, enable the "foo" auth method will make it accessible at `/auth/foo`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as plugin_name.

        description : typing.Optional[str]
            User-friendly description for this credential backend.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "userpass"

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
            await client.auth.enable_method(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_method(
            path,
            config=config,
            description=description,
            local=local,
            options=options,
            seal_wrap=seal_wrap,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def disable_method(self, path: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This endpoint disables the auth method at the given auth path. This endpoint requires sudo capability in addition to any path-specific capabilities.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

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
            await client.auth.disable_method(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_method(path, request_options=request_options)
        return _response.data
