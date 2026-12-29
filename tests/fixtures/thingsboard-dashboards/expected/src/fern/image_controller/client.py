

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.json_node import JsonNode
from ..types.page_data_tb_resource_info import PageDataTbResourceInfo
from ..types.resource_export_data import ResourceExportData
from ..types.resource_export_data_sub_type import ResourceExportDataSubType
from ..types.resource_export_data_type import ResourceExportDataType
from ..types.tb_image_delete_result import TbImageDeleteResult
from ..types.tb_resource_id import TbResourceId
from ..types.tb_resource_info import TbResourceInfo
from ..types.tb_resource_info_resource_sub_type import TbResourceInfoResourceSubType
from ..types.tb_resource_info_resource_type import TbResourceInfoResourceType
from ..types.tenant_id import TenantId
from .raw_client import AsyncRawImageControllerClient, RawImageControllerClient
from .types.delete_image_request_type import DeleteImageRequestType
from .types.download_image_preview_request_type import DownloadImagePreviewRequestType
from .types.download_image_request_type import DownloadImageRequestType
from .types.export_image_request_type import ExportImageRequestType
from .types.get_image_info_request_type import GetImageInfoRequestType
from .types.get_images_request_image_sub_type import GetImagesRequestImageSubType
from .types.get_images_request_sort_order import GetImagesRequestSortOrder
from .types.get_images_request_sort_property import GetImagesRequestSortProperty
from .types.update_image_info_request_type import UpdateImageInfoRequestType
from .types.update_image_public_status_request_type import UpdateImagePublicStatusRequestType
from .types.update_image_request_type import UpdateImageRequestType


OMIT = typing.cast(typing.Any, ...)


class ImageControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImageControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImageControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImageControllerClient
        """
        return self._raw_client

    def download_image(
        self,
        type: DownloadImageRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        type : DownloadImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_image(
            type, key, if_none_match=if_none_match, accept_encoding=accept_encoding, request_options=request_options
        ) as r:
            yield from r.data

    def update_image(
        self,
        type: UpdateImageRequestType,
        key: str,
        *,
        file: core.File,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : UpdateImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        from fern.image_controller import UpdateImageRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.update_image(
            type=UpdateImageRequestType.TENANT,
            key="key",
        )
        """
        _response = self._raw_client.update_image(type, key, file=file, request_options=request_options)
        return _response.data

    def delete_image(
        self,
        type: DeleteImageRequestType,
        key: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbImageDeleteResult:
        """
        Parameters
        ----------
        type : DeleteImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbImageDeleteResult
            OK

        Examples
        --------
        from fern.image_controller import DeleteImageRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.delete_image(
            type=DeleteImageRequestType.TENANT,
            key="key",
        )
        """
        _response = self._raw_client.delete_image(type, key, force=force, request_options=request_options)
        return _response.data

    def update_image_public_status(
        self,
        type: UpdateImagePublicStatusRequestType,
        key: str,
        is_public: bool,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : UpdateImagePublicStatusRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        is_public : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        from fern.image_controller import UpdateImagePublicStatusRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.update_image_public_status(
            type=UpdateImagePublicStatusRequestType.TENANT,
            key="key",
            is_public=True,
        )
        """
        _response = self._raw_client.update_image_public_status(type, key, is_public, request_options=request_options)
        return _response.data

    def get_image_info(
        self, type: GetImageInfoRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : GetImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        from fern.image_controller import GetImageInfoRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.get_image_info(
            type=GetImageInfoRequestType.TENANT,
            key="key",
        )
        """
        _response = self._raw_client.get_image_info(type, key, request_options=request_options)
        return _response.data

    def update_image_info(
        self,
        type: UpdateImageInfoRequestType,
        key: str,
        *,
        id: typing.Optional[TbResourceId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        title: typing.Optional[str] = OMIT,
        resource_type: typing.Optional[TbResourceInfoResourceType] = OMIT,
        resource_sub_type: typing.Optional[TbResourceInfoResourceSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        name: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        link: typing.Optional[str] = OMIT,
        public_link: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : UpdateImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        id : typing.Optional[TbResourceId]
            JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.

        created_time : typing.Optional[int]
            Timestamp of the resource creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the resource can't be changed.

        title : typing.Optional[str]
            Resource title.

        resource_type : typing.Optional[TbResourceInfoResourceType]
            Resource type.

        resource_sub_type : typing.Optional[TbResourceInfoResourceSubType]
            Resource sub type.

        resource_key : typing.Optional[str]
            Resource key.

        public_resource_key : typing.Optional[str]

        etag : typing.Optional[str]
            Resource etag.

        file_name : typing.Optional[str]
            Resource file name.

        descriptor : typing.Optional[JsonNode]

        name : typing.Optional[str]

        public : typing.Optional[bool]

        link : typing.Optional[str]

        public_link : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        from fern.image_controller import UpdateImageInfoRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.update_image_info(
            type=UpdateImageInfoRequestType.TENANT,
            key="key",
        )
        """
        _response = self._raw_client.update_image_info(
            type,
            key,
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            title=title,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            resource_key=resource_key,
            public_resource_key=public_resource_key,
            etag=etag,
            file_name=file_name,
            descriptor=descriptor,
            name=name,
            public=public,
            link=link,
            public_link=public_link,
            request_options=request_options,
        )
        return _response.data

    def import_image(
        self,
        *,
        link: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        type: typing.Optional[ResourceExportDataType] = OMIT,
        sub_type: typing.Optional[ResourceExportDataSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        media_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        link : typing.Optional[str]

        title : typing.Optional[str]

        type : typing.Optional[ResourceExportDataType]

        sub_type : typing.Optional[ResourceExportDataSubType]

        resource_key : typing.Optional[str]

        file_name : typing.Optional[str]

        public_resource_key : typing.Optional[str]

        is_public : typing.Optional[bool]

        media_type : typing.Optional[str]

        data : typing.Optional[str]

        public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.import_image()
        """
        _response = self._raw_client.import_image(
            link=link,
            title=title,
            type=type,
            sub_type=sub_type,
            resource_key=resource_key,
            file_name=file_name,
            public_resource_key=public_resource_key,
            is_public=is_public,
            media_type=media_type,
            data=data,
            public=public,
            request_options=request_options,
        )
        return _response.data

    def upload_image(
        self,
        *,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        image_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        title : typing.Optional[str]

        image_sub_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.upload_image()
        """
        _response = self._raw_client.upload_image(
            file=file, title=title, image_sub_type=image_sub_type, request_options=request_options
        )
        return _response.data

    def get_images(
        self,
        *,
        page_size: int,
        page: int,
        image_sub_type: typing.Optional[GetImagesRequestImageSubType] = None,
        include_system_images: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetImagesRequestSortProperty] = None,
        sort_order: typing.Optional[GetImagesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDataTbResourceInfo:
        """
        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        image_sub_type : typing.Optional[GetImagesRequestImageSubType]
            A string value representing resource sub-type.

        include_system_images : typing.Optional[bool]
            Use 'true' to include system images. Disabled by default. Ignored for requests by users with system administrator authority.

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetImagesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetImagesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageDataTbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.get_images(
            page_size=1,
            page=1,
        )
        """
        _response = self._raw_client.get_images(
            page_size=page_size,
            page=page,
            image_sub_type=image_sub_type,
            include_system_images=include_system_images,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    def download_image_preview(
        self,
        type: DownloadImagePreviewRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        type : DownloadImagePreviewRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_image_preview(
            type, key, if_none_match=if_none_match, accept_encoding=accept_encoding, request_options=request_options
        ) as r:
            yield from r.data

    def export_image(
        self, type: ExportImageRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResourceExportData:
        """
        Parameters
        ----------
        type : ExportImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceExportData
            OK

        Examples
        --------
        from fern.image_controller import ExportImageRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_controller.export_image(
            type=ExportImageRequestType.TENANT,
            key="key",
        )
        """
        _response = self._raw_client.export_image(type, key, request_options=request_options)
        return _response.data

    def download_public_image(
        self,
        public_resource_key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        public_resource_key : str

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_public_image(
            public_resource_key,
            if_none_match=if_none_match,
            accept_encoding=accept_encoding,
            request_options=request_options,
        ) as r:
            yield from r.data


class AsyncImageControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImageControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImageControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImageControllerClient
        """
        return self._raw_client

    async def download_image(
        self,
        type: DownloadImageRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        type : DownloadImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_image(
            type, key, if_none_match=if_none_match, accept_encoding=accept_encoding, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def update_image(
        self,
        type: UpdateImageRequestType,
        key: str,
        *,
        file: core.File,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : UpdateImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern.image_controller import UpdateImageRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.update_image(
                type=UpdateImageRequestType.TENANT,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_image(type, key, file=file, request_options=request_options)
        return _response.data

    async def delete_image(
        self,
        type: DeleteImageRequestType,
        key: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbImageDeleteResult:
        """
        Parameters
        ----------
        type : DeleteImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbImageDeleteResult
            OK

        Examples
        --------
        import asyncio

        from fern.image_controller import DeleteImageRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.delete_image(
                type=DeleteImageRequestType.TENANT,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_image(type, key, force=force, request_options=request_options)
        return _response.data

    async def update_image_public_status(
        self,
        type: UpdateImagePublicStatusRequestType,
        key: str,
        is_public: bool,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : UpdateImagePublicStatusRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        is_public : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern.image_controller import UpdateImagePublicStatusRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.update_image_public_status(
                type=UpdateImagePublicStatusRequestType.TENANT,
                key="key",
                is_public=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_image_public_status(
            type, key, is_public, request_options=request_options
        )
        return _response.data

    async def get_image_info(
        self, type: GetImageInfoRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : GetImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern.image_controller import GetImageInfoRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.get_image_info(
                type=GetImageInfoRequestType.TENANT,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_image_info(type, key, request_options=request_options)
        return _response.data

    async def update_image_info(
        self,
        type: UpdateImageInfoRequestType,
        key: str,
        *,
        id: typing.Optional[TbResourceId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        title: typing.Optional[str] = OMIT,
        resource_type: typing.Optional[TbResourceInfoResourceType] = OMIT,
        resource_sub_type: typing.Optional[TbResourceInfoResourceSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        name: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        link: typing.Optional[str] = OMIT,
        public_link: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        type : UpdateImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        id : typing.Optional[TbResourceId]
            JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.

        created_time : typing.Optional[int]
            Timestamp of the resource creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the resource can't be changed.

        title : typing.Optional[str]
            Resource title.

        resource_type : typing.Optional[TbResourceInfoResourceType]
            Resource type.

        resource_sub_type : typing.Optional[TbResourceInfoResourceSubType]
            Resource sub type.

        resource_key : typing.Optional[str]
            Resource key.

        public_resource_key : typing.Optional[str]

        etag : typing.Optional[str]
            Resource etag.

        file_name : typing.Optional[str]
            Resource file name.

        descriptor : typing.Optional[JsonNode]

        name : typing.Optional[str]

        public : typing.Optional[bool]

        link : typing.Optional[str]

        public_link : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern.image_controller import UpdateImageInfoRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.update_image_info(
                type=UpdateImageInfoRequestType.TENANT,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_image_info(
            type,
            key,
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            title=title,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            resource_key=resource_key,
            public_resource_key=public_resource_key,
            etag=etag,
            file_name=file_name,
            descriptor=descriptor,
            name=name,
            public=public,
            link=link,
            public_link=public_link,
            request_options=request_options,
        )
        return _response.data

    async def import_image(
        self,
        *,
        link: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        type: typing.Optional[ResourceExportDataType] = OMIT,
        sub_type: typing.Optional[ResourceExportDataSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        media_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        link : typing.Optional[str]

        title : typing.Optional[str]

        type : typing.Optional[ResourceExportDataType]

        sub_type : typing.Optional[ResourceExportDataSubType]

        resource_key : typing.Optional[str]

        file_name : typing.Optional[str]

        public_resource_key : typing.Optional[str]

        is_public : typing.Optional[bool]

        media_type : typing.Optional[str]

        data : typing.Optional[str]

        public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.import_image()


        asyncio.run(main())
        """
        _response = await self._raw_client.import_image(
            link=link,
            title=title,
            type=type,
            sub_type=sub_type,
            resource_key=resource_key,
            file_name=file_name,
            public_resource_key=public_resource_key,
            is_public=is_public,
            media_type=media_type,
            data=data,
            public=public,
            request_options=request_options,
        )
        return _response.data

    async def upload_image(
        self,
        *,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        image_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        title : typing.Optional[str]

        image_sub_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.upload_image()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_image(
            file=file, title=title, image_sub_type=image_sub_type, request_options=request_options
        )
        return _response.data

    async def get_images(
        self,
        *,
        page_size: int,
        page: int,
        image_sub_type: typing.Optional[GetImagesRequestImageSubType] = None,
        include_system_images: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetImagesRequestSortProperty] = None,
        sort_order: typing.Optional[GetImagesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDataTbResourceInfo:
        """
        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        image_sub_type : typing.Optional[GetImagesRequestImageSubType]
            A string value representing resource sub-type.

        include_system_images : typing.Optional[bool]
            Use 'true' to include system images. Disabled by default. Ignored for requests by users with system administrator authority.

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetImagesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetImagesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageDataTbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.get_images(
                page_size=1,
                page=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_images(
            page_size=page_size,
            page=page,
            image_sub_type=image_sub_type,
            include_system_images=include_system_images,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    async def download_image_preview(
        self,
        type: DownloadImagePreviewRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        type : DownloadImagePreviewRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_image_preview(
            type, key, if_none_match=if_none_match, accept_encoding=accept_encoding, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def export_image(
        self, type: ExportImageRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResourceExportData:
        """
        Parameters
        ----------
        type : ExportImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceExportData
            OK

        Examples
        --------
        import asyncio

        from fern.image_controller import ExportImageRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_controller.export_image(
                type=ExportImageRequestType.TENANT,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_image(type, key, request_options=request_options)
        return _response.data

    async def download_public_image(
        self,
        public_resource_key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        public_resource_key : str

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_public_image(
            public_resource_key,
            if_none_match=if_none_match,
            accept_encoding=accept_encoding,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk
