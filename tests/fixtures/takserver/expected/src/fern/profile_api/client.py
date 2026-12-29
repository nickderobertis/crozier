

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProfileApiClient, RawProfileApiClient


class ProfileApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileApiClient
        """
        return self._raw_client

    def get_profile_mp(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.get_profile_mp(
            name="name",
        )
        """
        _response = self._raw_client.get_profile_mp(name, request_options=request_options)
        return _response.data

    def head_profile_mp(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.head_profile_mp(
            name="name",
        )
        """
        _response = self._raw_client.head_profile_mp(name, request_options=request_options)
        return _response.headers

    def tls_get_profile_directory_content(
        self,
        tool_name: str,
        *,
        client_uid: str,
        relative_path: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sync_secago: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tool_name : str

        client_uid : str

        relative_path : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        sync_secago : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.tls_get_profile_directory_content(
            tool_name="toolName",
            relative_path=["relativePath"],
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.tls_get_profile_directory_content(
            tool_name,
            client_uid=client_uid,
            relative_path=relative_path,
            sync_secago=sync_secago,
            request_options=request_options,
        )
        return _response.data

    def get_enrollment_time_profiles(
        self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.get_enrollment_time_profiles(
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_enrollment_time_profiles(
            client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def get_tool_profiles(
        self,
        tool_name: str,
        *,
        client_uid: str,
        sync_secago: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        tool_name : str

        client_uid : str

        sync_secago : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.get_tool_profiles(
            tool_name="toolName",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_tool_profiles(
            tool_name, client_uid=client_uid, sync_secago=sync_secago, request_options=request_options
        )
        return _response.data

    def device_get_profile_directory_content(
        self,
        tool_name: str,
        *,
        client_uid: str,
        relative_path: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sync_secago: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tool_name : str

        client_uid : str

        relative_path : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        sync_secago : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.device_get_profile_directory_content(
            tool_name="toolName",
            relative_path=["relativePath"],
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.device_get_profile_directory_content(
            tool_name,
            client_uid=client_uid,
            relative_path=relative_path,
            sync_secago=sync_secago,
            request_options=request_options,
        )
        return _response.data

    def get_connection_time_profiles(
        self, *, sync_secago: int, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        sync_secago : int

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_api.get_connection_time_profiles(
            sync_secago=1000000,
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_connection_time_profiles(
            sync_secago=sync_secago, client_uid=client_uid, request_options=request_options
        )
        return _response.data


class AsyncProfileApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileApiClient
        """
        return self._raw_client

    async def get_profile_mp(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.get_profile_mp(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_profile_mp(name, request_options=request_options)
        return _response.data

    async def head_profile_mp(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.head_profile_mp(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.head_profile_mp(name, request_options=request_options)
        return _response.headers

    async def tls_get_profile_directory_content(
        self,
        tool_name: str,
        *,
        client_uid: str,
        relative_path: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sync_secago: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tool_name : str

        client_uid : str

        relative_path : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        sync_secago : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.tls_get_profile_directory_content(
                tool_name="toolName",
                relative_path=["relativePath"],
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.tls_get_profile_directory_content(
            tool_name,
            client_uid=client_uid,
            relative_path=relative_path,
            sync_secago=sync_secago,
            request_options=request_options,
        )
        return _response.data

    async def get_enrollment_time_profiles(
        self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.get_enrollment_time_profiles(
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_enrollment_time_profiles(
            client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def get_tool_profiles(
        self,
        tool_name: str,
        *,
        client_uid: str,
        sync_secago: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        tool_name : str

        client_uid : str

        sync_secago : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.get_tool_profiles(
                tool_name="toolName",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tool_profiles(
            tool_name, client_uid=client_uid, sync_secago=sync_secago, request_options=request_options
        )
        return _response.data

    async def device_get_profile_directory_content(
        self,
        tool_name: str,
        *,
        client_uid: str,
        relative_path: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sync_secago: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tool_name : str

        client_uid : str

        relative_path : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        sync_secago : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.device_get_profile_directory_content(
                tool_name="toolName",
                relative_path=["relativePath"],
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.device_get_profile_directory_content(
            tool_name,
            client_uid=client_uid,
            relative_path=relative_path,
            sync_secago=sync_secago,
            request_options=request_options,
        )
        return _response.data

    async def get_connection_time_profiles(
        self, *, sync_secago: int, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        sync_secago : int

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_api.get_connection_time_profiles(
                sync_secago=1000000,
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connection_time_profiles(
            sync_secago=sync_secago, client_uid=client_uid, request_options=request_options
        )
        return _response.data
