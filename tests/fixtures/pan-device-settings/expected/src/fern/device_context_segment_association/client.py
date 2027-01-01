

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_context_segment_association import DeviceContextSegmentAssociation
from .raw_client import AsyncRawDeviceContextSegmentAssociationClient, RawDeviceContextSegmentAssociationClient
from .types.list_device_context_segment_association_response import ListDeviceContextSegmentAssociationResponse


OMIT = typing.cast(typing.Any, ...)


class DeviceContextSegmentAssociationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeviceContextSegmentAssociationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeviceContextSegmentAssociationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeviceContextSegmentAssociationClient
        """
        return self._raw_client

    def list_device_context_segment_association(
        self,
        *,
        name: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListDeviceContextSegmentAssociationResponse:
        """
        Retrieve a list of device context segment associations.

        Parameters
        ----------
        name : typing.Optional[str]
            The name of the resource

        offset : typing.Optional[int]
            The offset into the list of results returned

        limit : typing.Optional[int]
            The maximum number of results per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDeviceContextSegmentAssociationResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_context_segment_association.list_device_context_segment_association()
        """
        _response = self._raw_client.list_device_context_segment_association(
            name=name, offset=offset, limit=limit, request_options=request_options
        )
        return _response.data

    def create_device_context_segment_association(
        self, *, request: DeviceContextSegmentAssociation, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceContextSegmentAssociation:
        """
        Create a new device context segment association.

        Parameters
        ----------
        request : DeviceContextSegmentAssociation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceContextSegmentAssociation
            OK

        Examples
        --------
        from fern import DeviceContextSegmentAssociationFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_context_segment_association.create_device_context_segment_association(
            request=DeviceContextSegmentAssociationFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_device_context_segment_association(
            request=request, request_options=request_options
        )
        return _response.data

    def delete_device_context_segment_association_by_name(
        self,
        *,
        name: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete one or more device context segment associations by name.

        Parameters
        ----------
        name : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The name of the device context segment associations to delete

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
        client.device_context_segment_association.delete_device_context_segment_association_by_name(
            name=["name"],
        )
        """
        _response = self._raw_client.delete_device_context_segment_association_by_name(
            name=name, request_options=request_options
        )
        return _response.data

    def get_device_context_segment_association_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceContextSegmentAssociation:
        """
        Retrieve an existing device context segment association by ID.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceContextSegmentAssociation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_context_segment_association.get_device_context_segment_association_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_device_context_segment_association_by_id(id, request_options=request_options)
        return _response.data

    def update_device_context_segment_association_by_id(
        self,
        id: str,
        *,
        request: DeviceContextSegmentAssociation,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceContextSegmentAssociation:
        """
        Update an existing device context segment association.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : DeviceContextSegmentAssociation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceContextSegmentAssociation
            OK

        Examples
        --------
        from fern import DeviceContextSegmentAssociationFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_context_segment_association.update_device_context_segment_association_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=DeviceContextSegmentAssociationFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_device_context_segment_association_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_device_context_segment_association_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a device context segment association by ID.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
        client.device_context_segment_association.delete_device_context_segment_association_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_device_context_segment_association_by_id(
            id, request_options=request_options
        )
        return _response.data


class AsyncDeviceContextSegmentAssociationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeviceContextSegmentAssociationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeviceContextSegmentAssociationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeviceContextSegmentAssociationClient
        """
        return self._raw_client

    async def list_device_context_segment_association(
        self,
        *,
        name: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListDeviceContextSegmentAssociationResponse:
        """
        Retrieve a list of device context segment associations.

        Parameters
        ----------
        name : typing.Optional[str]
            The name of the resource

        offset : typing.Optional[int]
            The offset into the list of results returned

        limit : typing.Optional[int]
            The maximum number of results per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDeviceContextSegmentAssociationResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_context_segment_association.list_device_context_segment_association()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_device_context_segment_association(
            name=name, offset=offset, limit=limit, request_options=request_options
        )
        return _response.data

    async def create_device_context_segment_association(
        self, *, request: DeviceContextSegmentAssociation, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceContextSegmentAssociation:
        """
        Create a new device context segment association.

        Parameters
        ----------
        request : DeviceContextSegmentAssociation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceContextSegmentAssociation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeviceContextSegmentAssociationFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_context_segment_association.create_device_context_segment_association(
                request=DeviceContextSegmentAssociationFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_device_context_segment_association(
            request=request, request_options=request_options
        )
        return _response.data

    async def delete_device_context_segment_association_by_name(
        self,
        *,
        name: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete one or more device context segment associations by name.

        Parameters
        ----------
        name : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The name of the device context segment associations to delete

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
            await client.device_context_segment_association.delete_device_context_segment_association_by_name(
                name=["name"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_device_context_segment_association_by_name(
            name=name, request_options=request_options
        )
        return _response.data

    async def get_device_context_segment_association_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceContextSegmentAssociation:
        """
        Retrieve an existing device context segment association by ID.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceContextSegmentAssociation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_context_segment_association.get_device_context_segment_association_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_context_segment_association_by_id(
            id, request_options=request_options
        )
        return _response.data

    async def update_device_context_segment_association_by_id(
        self,
        id: str,
        *,
        request: DeviceContextSegmentAssociation,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceContextSegmentAssociation:
        """
        Update an existing device context segment association.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : DeviceContextSegmentAssociation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceContextSegmentAssociation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeviceContextSegmentAssociationFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_context_segment_association.update_device_context_segment_association_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=DeviceContextSegmentAssociationFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_device_context_segment_association_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_device_context_segment_association_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a device context segment association by ID.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
            await client.device_context_segment_association.delete_device_context_segment_association_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_device_context_segment_association_by_id(
            id, request_options=request_options
        )
        return _response.data
