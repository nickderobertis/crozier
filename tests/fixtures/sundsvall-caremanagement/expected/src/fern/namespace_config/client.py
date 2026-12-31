

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.namespace_config import NamespaceConfig
from .raw_client import AsyncRawNamespaceConfigClient, RawNamespaceConfigClient


OMIT = typing.cast(typing.Any, ...)


class NamespaceConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNamespaceConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNamespaceConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNamespaceConfigClient
        """
        return self._raw_client

    def read_namespace_config(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NamespaceConfig:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NamespaceConfig
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespace_config.read_namespace_config(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
        )
        """
        _response = self._raw_client.read_namespace_config(municipality_id, namespace, request_options=request_options)
        return _response.data

    def create_namespace_config(
        self,
        municipality_id: str,
        namespace: str,
        *,
        id: typing.Optional[int] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        short_code: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        id : typing.Optional[int]
            Unique identifier

        display_name : typing.Optional[str]
            Display name of the namespace

        short_code : typing.Optional[str]
            Short code for the namespace

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespace_config.create_namespace_config(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
        )
        """
        _response = self._raw_client.create_namespace_config(
            municipality_id,
            namespace,
            id=id,
            display_name=display_name,
            short_code=short_code,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def delete_namespace_config(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespace_config.delete_namespace_config(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
        )
        """
        _response = self._raw_client.delete_namespace_config(
            municipality_id, namespace, request_options=request_options
        )
        return _response.data

    def update_namespace_config(
        self,
        municipality_id: str,
        namespace: str,
        *,
        id: typing.Optional[int] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        short_code: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        id : typing.Optional[int]
            Unique identifier

        display_name : typing.Optional[str]
            Display name of the namespace

        short_code : typing.Optional[str]
            Short code for the namespace

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespace_config.update_namespace_config(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
        )
        """
        _response = self._raw_client.update_namespace_config(
            municipality_id,
            namespace,
            id=id,
            display_name=display_name,
            short_code=short_code,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data


class AsyncNamespaceConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNamespaceConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNamespaceConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNamespaceConfigClient
        """
        return self._raw_client

    async def read_namespace_config(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NamespaceConfig:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NamespaceConfig
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.namespace_config.read_namespace_config(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_namespace_config(
            municipality_id, namespace, request_options=request_options
        )
        return _response.data

    async def create_namespace_config(
        self,
        municipality_id: str,
        namespace: str,
        *,
        id: typing.Optional[int] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        short_code: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        id : typing.Optional[int]
            Unique identifier

        display_name : typing.Optional[str]
            Display name of the namespace

        short_code : typing.Optional[str]
            Short code for the namespace

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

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
            await client.namespace_config.create_namespace_config(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_namespace_config(
            municipality_id,
            namespace,
            id=id,
            display_name=display_name,
            short_code=short_code,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def delete_namespace_config(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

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
            await client.namespace_config.delete_namespace_config(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_namespace_config(
            municipality_id, namespace, request_options=request_options
        )
        return _response.data

    async def update_namespace_config(
        self,
        municipality_id: str,
        namespace: str,
        *,
        id: typing.Optional[int] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        short_code: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        id : typing.Optional[int]
            Unique identifier

        display_name : typing.Optional[str]
            Display name of the namespace

        short_code : typing.Optional[str]
            Short code for the namespace

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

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
            await client.namespace_config.update_namespace_config(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_namespace_config(
            municipality_id,
            namespace,
            id=id,
            display_name=display_name,
            short_code=short_code,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data
