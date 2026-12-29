

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.did_document_dto import DidDocumentDto
from ..types.service_dto import ServiceDto
from .raw_client import AsyncRawManagementDidClient, RawManagementDidClient
from .types.did_management_controller_get_services_request_order import DidManagementControllerGetServicesRequestOrder


OMIT = typing.cast(typing.Any, ...)


class ManagementDidClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementDidClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementDidClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementDidClient
        """
        return self._raw_client

    def did_management_controller_get_did_document(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidDocumentDto:
        """
        Retrieves the current DID document for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidDocumentDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_did.did_management_controller_get_did_document()
        """
        _response = self._raw_client.did_management_controller_get_did_document(request_options=request_options)
        return _response.data

    def did_management_controller_get_services(
        self,
        *,
        order: typing.Optional[DidManagementControllerGetServicesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ServiceDto]:
        """
        Retrieves the currently registered DID services for this wallet

        Parameters
        ----------
        order : typing.Optional[DidManagementControllerGetServicesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ServiceDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_did.did_management_controller_get_services()
        """
        _response = self._raw_client.did_management_controller_get_services(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def did_management_controller_add_service(
        self, *, id: str, type: str, service_endpoint: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceDto:
        """
        Registers a new DID service for this wallet

        Parameters
        ----------
        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_did.did_management_controller_add_service(
            id="b86483f3-3792-4a54-b11e-f1c6face9935",
            type="connector",
            service_endpoint="https://dataspace.example/connector",
        )
        """
        _response = self._raw_client.did_management_controller_add_service(
            id=id, type=type, service_endpoint=service_endpoint, request_options=request_options
        )
        return _response.data

    def did_management_controller_update_service(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        service_endpoint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceDto:
        """
        Updates an existing DID service for this wallet

        Parameters
        ----------
        id_ : str

        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_did.did_management_controller_update_service(
            id_="id",
            id="b86483f3-3792-4a54-b11e-f1c6face9935",
            type="connector",
            service_endpoint="https://dataspace.example/connector",
        )
        """
        _response = self._raw_client.did_management_controller_update_service(
            id_, id=id, type=type, service_endpoint=service_endpoint, request_options=request_options
        )
        return _response.data

    def did_management_controller_delete_service(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing DID service for this wallet

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_did.did_management_controller_delete_service(
            id="id",
        )
        """
        _response = self._raw_client.did_management_controller_delete_service(id, request_options=request_options)
        return _response.data


class AsyncManagementDidClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementDidClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementDidClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementDidClient
        """
        return self._raw_client

    async def did_management_controller_get_did_document(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidDocumentDto:
        """
        Retrieves the current DID document for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidDocumentDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_did.did_management_controller_get_did_document()


        asyncio.run(main())
        """
        _response = await self._raw_client.did_management_controller_get_did_document(request_options=request_options)
        return _response.data

    async def did_management_controller_get_services(
        self,
        *,
        order: typing.Optional[DidManagementControllerGetServicesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ServiceDto]:
        """
        Retrieves the currently registered DID services for this wallet

        Parameters
        ----------
        order : typing.Optional[DidManagementControllerGetServicesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ServiceDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_did.did_management_controller_get_services()


        asyncio.run(main())
        """
        _response = await self._raw_client.did_management_controller_get_services(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def did_management_controller_add_service(
        self, *, id: str, type: str, service_endpoint: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceDto:
        """
        Registers a new DID service for this wallet

        Parameters
        ----------
        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_did.did_management_controller_add_service(
                id="b86483f3-3792-4a54-b11e-f1c6face9935",
                type="connector",
                service_endpoint="https://dataspace.example/connector",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.did_management_controller_add_service(
            id=id, type=type, service_endpoint=service_endpoint, request_options=request_options
        )
        return _response.data

    async def did_management_controller_update_service(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        service_endpoint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceDto:
        """
        Updates an existing DID service for this wallet

        Parameters
        ----------
        id_ : str

        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_did.did_management_controller_update_service(
                id_="id",
                id="b86483f3-3792-4a54-b11e-f1c6face9935",
                type="connector",
                service_endpoint="https://dataspace.example/connector",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.did_management_controller_update_service(
            id_, id=id, type=type, service_endpoint=service_endpoint, request_options=request_options
        )
        return _response.data

    async def did_management_controller_delete_service(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing DID service for this wallet

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_did.did_management_controller_delete_service(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.did_management_controller_delete_service(id, request_options=request_options)
        return _response.data
