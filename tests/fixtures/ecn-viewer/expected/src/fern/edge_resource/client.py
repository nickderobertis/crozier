

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.edge_resource_create_response import EdgeResourceCreateResponse
from ..types.edge_resource_display import EdgeResourceDisplay
from ..types.edge_resource_get_response import EdgeResourceGetResponse
from ..types.edge_resource_http_interface import EdgeResourceHttpInterface
from ..types.edge_resources_list_response import EdgeResourcesListResponse
from .raw_client import AsyncRawEdgeResourceClient, RawEdgeResourceClient


OMIT = typing.cast(typing.Any, ...)


class EdgeResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEdgeResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEdgeResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEdgeResourceClient
        """
        return self._raw_client

    def get_edge_resources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EdgeResourcesListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourcesListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.edge_resource.get_edge_resources()
        """
        _response = self._raw_client.get_edge_resources(request_options=request_options)
        return _response.data

    def get_edge_resource_detail(
        self, name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EdgeResourceGetResponse:
        """
        Parameters
        ----------
        name : str
            Edge Resource name

        version : str
            Edge Resource version

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourceGetResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.edge_resource.get_edge_resource_detail(
            name="name",
            version="version",
        )
        """
        _response = self._raw_client.get_edge_resource_detail(name, version, request_options=request_options)
        return _response.data

    def put_edge_resource(
        self,
        name_: str,
        version_: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        interface_protocol: typing.Optional[str] = OMIT,
        display: typing.Optional[EdgeResourceDisplay] = OMIT,
        interface: typing.Optional[EdgeResourceHttpInterface] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EdgeResourceCreateResponse:
        """
        Parameters
        ----------
        name_ : str
            Edge Resource name

        version_ : str
            Edge Resource version

        name : typing.Optional[str]

        description : typing.Optional[str]

        version : typing.Optional[str]

        interface_protocol : typing.Optional[str]

        display : typing.Optional[EdgeResourceDisplay]

        interface : typing.Optional[EdgeResourceHttpInterface]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourceCreateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.edge_resource.put_edge_resource(
            name_="name",
            version_="version",
        )
        """
        _response = self._raw_client.put_edge_resource(
            name_,
            version_,
            name=name,
            description=description,
            version=version,
            interface_protocol=interface_protocol,
            display=display,
            interface=interface,
            request_options=request_options,
        )
        return _response.data

    def delete_edge_resource(
        self, name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Edge Resource name

        version : str
            Edge Resource version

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
        client.edge_resource.delete_edge_resource(
            name="name",
            version="version",
        )
        """
        _response = self._raw_client.delete_edge_resource(name, version, request_options=request_options)
        return _response.data

    def get_edge_resource_versions(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EdgeResourcesListResponse:
        """
        Parameters
        ----------
        name : str
            Edge Resource name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourcesListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.edge_resource.get_edge_resource_versions(
            name="name",
        )
        """
        _response = self._raw_client.get_edge_resource_versions(name, request_options=request_options)
        return _response.data

    def post_edge_resource(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        interface_protocol: typing.Optional[str] = OMIT,
        display: typing.Optional[EdgeResourceDisplay] = OMIT,
        interface: typing.Optional[EdgeResourceHttpInterface] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EdgeResourceCreateResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        version : typing.Optional[str]

        interface_protocol : typing.Optional[str]

        display : typing.Optional[EdgeResourceDisplay]

        interface : typing.Optional[EdgeResourceHttpInterface]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourceCreateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.edge_resource.post_edge_resource()
        """
        _response = self._raw_client.post_edge_resource(
            name=name,
            description=description,
            version=version,
            interface_protocol=interface_protocol,
            display=display,
            interface=interface,
            request_options=request_options,
        )
        return _response.data

    def post_edge_resource_link(
        self,
        name: str,
        version: str,
        *,
        uuid_: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Edge Resource Name

        version : str
            Edge Resource Version

        uuid_ : typing.Optional[str]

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
        client.edge_resource.post_edge_resource_link(
            name="name",
            version="version",
        )
        """
        _response = self._raw_client.post_edge_resource_link(
            name, version, uuid_=uuid_, request_options=request_options
        )
        return _response.data

    def delete_edge_resource_link(
        self,
        name: str,
        version: str,
        *,
        uuid_: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Edge Resource Name

        version : str
            Edge Resource Version

        uuid_ : typing.Optional[str]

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
        client.edge_resource.delete_edge_resource_link(
            name="name",
            version="version",
        )
        """
        _response = self._raw_client.delete_edge_resource_link(
            name, version, uuid_=uuid_, request_options=request_options
        )
        return _response.data


class AsyncEdgeResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEdgeResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEdgeResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEdgeResourceClient
        """
        return self._raw_client

    async def get_edge_resources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EdgeResourcesListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourcesListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.edge_resource.get_edge_resources()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_resources(request_options=request_options)
        return _response.data

    async def get_edge_resource_detail(
        self, name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EdgeResourceGetResponse:
        """
        Parameters
        ----------
        name : str
            Edge Resource name

        version : str
            Edge Resource version

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourceGetResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.edge_resource.get_edge_resource_detail(
                name="name",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_resource_detail(name, version, request_options=request_options)
        return _response.data

    async def put_edge_resource(
        self,
        name_: str,
        version_: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        interface_protocol: typing.Optional[str] = OMIT,
        display: typing.Optional[EdgeResourceDisplay] = OMIT,
        interface: typing.Optional[EdgeResourceHttpInterface] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EdgeResourceCreateResponse:
        """
        Parameters
        ----------
        name_ : str
            Edge Resource name

        version_ : str
            Edge Resource version

        name : typing.Optional[str]

        description : typing.Optional[str]

        version : typing.Optional[str]

        interface_protocol : typing.Optional[str]

        display : typing.Optional[EdgeResourceDisplay]

        interface : typing.Optional[EdgeResourceHttpInterface]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourceCreateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.edge_resource.put_edge_resource(
                name_="name",
                version_="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_edge_resource(
            name_,
            version_,
            name=name,
            description=description,
            version=version,
            interface_protocol=interface_protocol,
            display=display,
            interface=interface,
            request_options=request_options,
        )
        return _response.data

    async def delete_edge_resource(
        self, name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Edge Resource name

        version : str
            Edge Resource version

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
            await client.edge_resource.delete_edge_resource(
                name="name",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_edge_resource(name, version, request_options=request_options)
        return _response.data

    async def get_edge_resource_versions(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EdgeResourcesListResponse:
        """
        Parameters
        ----------
        name : str
            Edge Resource name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourcesListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.edge_resource.get_edge_resource_versions(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_resource_versions(name, request_options=request_options)
        return _response.data

    async def post_edge_resource(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        interface_protocol: typing.Optional[str] = OMIT,
        display: typing.Optional[EdgeResourceDisplay] = OMIT,
        interface: typing.Optional[EdgeResourceHttpInterface] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EdgeResourceCreateResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        version : typing.Optional[str]

        interface_protocol : typing.Optional[str]

        display : typing.Optional[EdgeResourceDisplay]

        interface : typing.Optional[EdgeResourceHttpInterface]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EdgeResourceCreateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.edge_resource.post_edge_resource()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_edge_resource(
            name=name,
            description=description,
            version=version,
            interface_protocol=interface_protocol,
            display=display,
            interface=interface,
            request_options=request_options,
        )
        return _response.data

    async def post_edge_resource_link(
        self,
        name: str,
        version: str,
        *,
        uuid_: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Edge Resource Name

        version : str
            Edge Resource Version

        uuid_ : typing.Optional[str]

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
            await client.edge_resource.post_edge_resource_link(
                name="name",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_edge_resource_link(
            name, version, uuid_=uuid_, request_options=request_options
        )
        return _response.data

    async def delete_edge_resource_link(
        self,
        name: str,
        version: str,
        *,
        uuid_: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Edge Resource Name

        version : str
            Edge Resource Version

        uuid_ : typing.Optional[str]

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
            await client.edge_resource.delete_edge_resource_link(
                name="name",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_edge_resource_link(
            name, version, uuid_=uuid_, request_options=request_options
        )
        return _response.data
