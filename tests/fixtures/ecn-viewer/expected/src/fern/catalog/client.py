

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.catalog_item_info_response import CatalogItemInfoResponse
from ..types.info_type_response import InfoTypeResponse
from ..types.microservice_container_images import MicroserviceContainerImages
from ..types.microservices_catalog_response import MicroservicesCatalogResponse
from .raw_client import AsyncRawCatalogClient, RawCatalogClient
from .types.create_microservice_catalog_item_response import CreateMicroserviceCatalogItemResponse


OMIT = typing.cast(typing.Any, ...)


class CatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCatalogClient
        """
        return self._raw_client

    def get_microservices_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroservicesCatalogResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroservicesCatalogResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.get_microservices_catalog()
        """
        _response = self._raw_client.get_microservices_catalog(request_options=request_options)
        return _response.data

    def create_microservice_catalog_item(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceCatalogItemResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceCatalogItemResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.create_microservice_catalog_item()
        """
        _response = self._raw_client.create_microservice_catalog_item(
            name=name,
            description=description,
            category=category,
            images=images,
            publisher=publisher,
            disk_required=disk_required,
            ram_required=ram_required,
            picture=picture,
            is_public=is_public,
            registry_id=registry_id,
            input_type=input_type,
            output_type=output_type,
            config_example=config_example,
            request_options=request_options,
        )
        return _response.data

    def get_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CatalogItemInfoResponse:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CatalogItemInfoResponse
            Catalog Item Info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.get_microservice_catalog_item(
            id="id",
        )
        """
        _response = self._raw_client.get_microservice_catalog_item(id, request_options=request_options)
        return _response.data

    def delete_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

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
        client.catalog.delete_microservice_catalog_item(
            id="id",
        )
        """
        _response = self._raw_client.delete_microservice_catalog_item(id, request_options=request_options)
        return _response.data

    def update_microservice_catalog_item(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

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
        client.catalog.update_microservice_catalog_item(
            id="id",
        )
        """
        _response = self._raw_client.update_microservice_catalog_item(
            id,
            name=name,
            description=description,
            category=category,
            images=images,
            publisher=publisher,
            disk_required=disk_required,
            ram_required=ram_required,
            picture=picture,
            is_public=is_public,
            registry_id=registry_id,
            input_type=input_type,
            output_type=output_type,
            config_example=config_example,
            request_options=request_options,
        )
        return _response.data


class AsyncCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCatalogClient
        """
        return self._raw_client

    async def get_microservices_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroservicesCatalogResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroservicesCatalogResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.get_microservices_catalog()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservices_catalog(request_options=request_options)
        return _response.data

    async def create_microservice_catalog_item(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceCatalogItemResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceCatalogItemResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.create_microservice_catalog_item()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_microservice_catalog_item(
            name=name,
            description=description,
            category=category,
            images=images,
            publisher=publisher,
            disk_required=disk_required,
            ram_required=ram_required,
            picture=picture,
            is_public=is_public,
            registry_id=registry_id,
            input_type=input_type,
            output_type=output_type,
            config_example=config_example,
            request_options=request_options,
        )
        return _response.data

    async def get_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CatalogItemInfoResponse:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CatalogItemInfoResponse
            Catalog Item Info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.get_microservice_catalog_item(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservice_catalog_item(id, request_options=request_options)
        return _response.data

    async def delete_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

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
            await client.catalog.delete_microservice_catalog_item(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_microservice_catalog_item(id, request_options=request_options)
        return _response.data

    async def update_microservice_catalog_item(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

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
            await client.catalog.update_microservice_catalog_item(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_microservice_catalog_item(
            id,
            name=name,
            description=description,
            category=category,
            images=images,
            publisher=publisher,
            disk_required=disk_required,
            ram_required=ram_required,
            picture=picture,
            is_public=is_public,
            registry_id=registry_id,
            input_type=input_type,
            output_type=output_type,
            config_example=config_example,
            request_options=request_options,
        )
        return _response.data
