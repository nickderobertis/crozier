

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.service import Service
from .raw_client import AsyncRawServicesClient, RawServicesClient
from .types.create_service_yaml_response import CreateServiceYamlResponse


OMIT = typing.cast(typing.Any, ...)


class ServicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServicesClient
        """
        return self._raw_client

    def get_services_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Service]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Service]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_services_list()
        """
        _response = self._raw_client.get_services_list(request_options=request_options)
        return _response.data

    def create_service(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        resource: typing.Optional[str] = OMIT,
        default_bridge: typing.Optional[str] = OMIT,
        bridge_port: typing.Optional[float] = OMIT,
        target_port: typing.Optional[float] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Service:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        type : typing.Optional[str]

        resource : typing.Optional[str]

        default_bridge : typing.Optional[str]

        bridge_port : typing.Optional[float]

        target_port : typing.Optional[float]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.create_service()
        """
        _response = self._raw_client.create_service(
            name=name,
            type=type,
            resource=resource,
            default_bridge=default_bridge,
            bridge_port=bridge_port,
            target_port=target_port,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def get_service_info(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> Service:
        """
        Parameters
        ----------
        name : str
            Service name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_service_info(
            name="name",
        )
        """
        _response = self._raw_client.get_service_info(name, request_options=request_options)
        return _response.data

    def delete_service(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Service name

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
        client.services.delete_service(
            name="name",
        )
        """
        _response = self._raw_client.delete_service(name, request_options=request_options)
        return _response.data

    def patch_service(
        self,
        name_: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        resource: typing.Optional[str] = OMIT,
        default_bridge: typing.Optional[str] = OMIT,
        bridge_port: typing.Optional[float] = OMIT,
        target_port: typing.Optional[float] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Service:
        """
        Parameters
        ----------
        name_ : str
            Service name

        name : typing.Optional[str]

        type : typing.Optional[str]

        resource : typing.Optional[str]

        default_bridge : typing.Optional[str]

        bridge_port : typing.Optional[float]

        target_port : typing.Optional[float]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.patch_service(
            name_="name",
        )
        """
        _response = self._raw_client.patch_service(
            name_,
            name=name,
            type=type,
            resource=resource,
            default_bridge=default_bridge,
            bridge_port=bridge_port,
            target_port=target_port,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def create_service_yaml(
        self, *, service: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateServiceYamlResponse:
        """
        Parameters
        ----------
        service : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateServiceYamlResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.create_service_yaml()
        """
        _response = self._raw_client.create_service_yaml(service=service, request_options=request_options)
        return _response.data

    def update_service_yaml(
        self,
        name: str,
        *,
        service: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Service:
        """
        Parameters
        ----------
        name : str
            Service name

        service : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.update_service_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_service_yaml(name, service=service, request_options=request_options)
        return _response.data


class AsyncServicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServicesClient
        """
        return self._raw_client

    async def get_services_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Service]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Service]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_services_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_services_list(request_options=request_options)
        return _response.data

    async def create_service(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        resource: typing.Optional[str] = OMIT,
        default_bridge: typing.Optional[str] = OMIT,
        bridge_port: typing.Optional[float] = OMIT,
        target_port: typing.Optional[float] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Service:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        type : typing.Optional[str]

        resource : typing.Optional[str]

        default_bridge : typing.Optional[str]

        bridge_port : typing.Optional[float]

        target_port : typing.Optional[float]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.create_service()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_service(
            name=name,
            type=type,
            resource=resource,
            default_bridge=default_bridge,
            bridge_port=bridge_port,
            target_port=target_port,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def get_service_info(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> Service:
        """
        Parameters
        ----------
        name : str
            Service name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_service_info(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_info(name, request_options=request_options)
        return _response.data

    async def delete_service(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Service name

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
            await client.services.delete_service(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_service(name, request_options=request_options)
        return _response.data

    async def patch_service(
        self,
        name_: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        resource: typing.Optional[str] = OMIT,
        default_bridge: typing.Optional[str] = OMIT,
        bridge_port: typing.Optional[float] = OMIT,
        target_port: typing.Optional[float] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Service:
        """
        Parameters
        ----------
        name_ : str
            Service name

        name : typing.Optional[str]

        type : typing.Optional[str]

        resource : typing.Optional[str]

        default_bridge : typing.Optional[str]

        bridge_port : typing.Optional[float]

        target_port : typing.Optional[float]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.patch_service(
                name_="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_service(
            name_,
            name=name,
            type=type,
            resource=resource,
            default_bridge=default_bridge,
            bridge_port=bridge_port,
            target_port=target_port,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def create_service_yaml(
        self, *, service: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateServiceYamlResponse:
        """
        Parameters
        ----------
        service : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateServiceYamlResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.create_service_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_service_yaml(service=service, request_options=request_options)
        return _response.data

    async def update_service_yaml(
        self,
        name: str,
        *,
        service: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Service:
        """
        Parameters
        ----------
        name : str
            Service name

        service : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Service
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.update_service_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service_yaml(name, service=service, request_options=request_options)
        return _response.data
