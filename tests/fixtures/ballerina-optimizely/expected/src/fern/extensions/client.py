

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.extension import Extension
from ..types.field import Field
from ..types.implementation import Implementation
from .raw_client import AsyncRawExtensionsClient, RawExtensionsClient


OMIT = typing.cast(typing.Any, ...)


class ExtensionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExtensionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExtensionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExtensionsClient
        """
        return self._raw_client

    def list_extensions(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Extension]:
        """
        List Extensions under a project

        Parameters
        ----------
        project_id : int
            The ID of the project you would like to list all extensions for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Extension]
            Return all extensions in the specified project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.extensions.list_extensions(
            project_id=1,
        )
        """
        _response = self._raw_client.list_extensions(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_extension(
        self,
        *,
        edit_url: str,
        implementation: Implementation,
        name: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        fields: typing.Optional[typing.Sequence[Field]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Extension:
        """
        Create a new Extension in a provided project

        Parameters
        ----------
        edit_url : str
            The URL to load when editing the extension

        implementation : Implementation

        name : str
            Name of the extension

        project_id : int
            The project the extension is in

        archived : typing.Optional[bool]
            Whether the extension is archived

        created : typing.Optional[dt.datetime]
            The time when the extension was initially created

        description : typing.Optional[str]
            The description for the extension

        enabled : typing.Optional[bool]
            Whether the extension is enabled. A disabled extension won't appear in the editor and won't be built into the snippet

        fields : typing.Optional[typing.Sequence[Field]]
            Array of editable fields in the extension

        id : typing.Optional[int]
            The unique identifier for the extension

        last_modified : typing.Optional[dt.datetime]
            The last time when the extension was modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Extension
            Return the created extension

        Examples
        --------
        from fern import FernApi, Implementation

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.extensions.create_extension(
            edit_url="edit_url",
            implementation=Implementation(),
            name="My Extension",
            project_id=1000,
        )
        """
        _response = self._raw_client.create_extension(
            edit_url=edit_url,
            implementation=implementation,
            name=name,
            project_id=project_id,
            archived=archived,
            created=created,
            description=description,
            enabled=enabled,
            fields=fields,
            id=id,
            last_modified=last_modified,
            request_options=request_options,
        )
        return _response.data

    def get_extension(self, extension_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Extension:
        """
        Get an Extension by ID

        Parameters
        ----------
        extension_id : int
            The ID of the extension you'd like to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Extension
            Return extension info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.extensions.get_extension(
            extension_id=1,
        )
        """
        _response = self._raw_client.get_extension(extension_id, request_options=request_options)
        return _response.data

    def delete_extension(self, extension_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive an Extension by ID

        Parameters
        ----------
        extension_id : int
            The ID of the extension you'd like to archive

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
        client.extensions.delete_extension(
            extension_id=1,
        )
        """
        _response = self._raw_client.delete_extension(extension_id, request_options=request_options)
        return _response.data

    def update_extension(
        self,
        extension_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        edit_url: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        fields: typing.Optional[typing.Sequence[Field]] = OMIT,
        implementation: typing.Optional[Implementation] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Extension:
        """
        Update an Extension

        Parameters
        ----------
        extension_id : int
            The extension ID of the extension you want to change

        archived : typing.Optional[bool]
            Whether the extension is archived

        description : typing.Optional[str]
            The description for the extension

        edit_url : typing.Optional[str]
            The URL to load when editing the extension

        enabled : typing.Optional[bool]
            Whether the extension is enabled

        fields : typing.Optional[typing.Sequence[Field]]
            Array of editable fields in the extension

        implementation : typing.Optional[Implementation]

        name : typing.Optional[str]
            Name of the extension

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Extension
            Return the updated extension

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.extensions.update_extension(
            extension_id=1,
        )
        """
        _response = self._raw_client.update_extension(
            extension_id,
            archived=archived,
            description=description,
            edit_url=edit_url,
            enabled=enabled,
            fields=fields,
            implementation=implementation,
            name=name,
            request_options=request_options,
        )
        return _response.data


class AsyncExtensionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExtensionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExtensionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExtensionsClient
        """
        return self._raw_client

    async def list_extensions(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Extension]:
        """
        List Extensions under a project

        Parameters
        ----------
        project_id : int
            The ID of the project you would like to list all extensions for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Extension]
            Return all extensions in the specified project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.extensions.list_extensions(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_extensions(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_extension(
        self,
        *,
        edit_url: str,
        implementation: Implementation,
        name: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        fields: typing.Optional[typing.Sequence[Field]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Extension:
        """
        Create a new Extension in a provided project

        Parameters
        ----------
        edit_url : str
            The URL to load when editing the extension

        implementation : Implementation

        name : str
            Name of the extension

        project_id : int
            The project the extension is in

        archived : typing.Optional[bool]
            Whether the extension is archived

        created : typing.Optional[dt.datetime]
            The time when the extension was initially created

        description : typing.Optional[str]
            The description for the extension

        enabled : typing.Optional[bool]
            Whether the extension is enabled. A disabled extension won't appear in the editor and won't be built into the snippet

        fields : typing.Optional[typing.Sequence[Field]]
            Array of editable fields in the extension

        id : typing.Optional[int]
            The unique identifier for the extension

        last_modified : typing.Optional[dt.datetime]
            The last time when the extension was modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Extension
            Return the created extension

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Implementation

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.extensions.create_extension(
                edit_url="edit_url",
                implementation=Implementation(),
                name="My Extension",
                project_id=1000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_extension(
            edit_url=edit_url,
            implementation=implementation,
            name=name,
            project_id=project_id,
            archived=archived,
            created=created,
            description=description,
            enabled=enabled,
            fields=fields,
            id=id,
            last_modified=last_modified,
            request_options=request_options,
        )
        return _response.data

    async def get_extension(
        self, extension_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Extension:
        """
        Get an Extension by ID

        Parameters
        ----------
        extension_id : int
            The ID of the extension you'd like to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Extension
            Return extension info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.extensions.get_extension(
                extension_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_extension(extension_id, request_options=request_options)
        return _response.data

    async def delete_extension(
        self, extension_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Archive an Extension by ID

        Parameters
        ----------
        extension_id : int
            The ID of the extension you'd like to archive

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
            await client.extensions.delete_extension(
                extension_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_extension(extension_id, request_options=request_options)
        return _response.data

    async def update_extension(
        self,
        extension_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        edit_url: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        fields: typing.Optional[typing.Sequence[Field]] = OMIT,
        implementation: typing.Optional[Implementation] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Extension:
        """
        Update an Extension

        Parameters
        ----------
        extension_id : int
            The extension ID of the extension you want to change

        archived : typing.Optional[bool]
            Whether the extension is archived

        description : typing.Optional[str]
            The description for the extension

        edit_url : typing.Optional[str]
            The URL to load when editing the extension

        enabled : typing.Optional[bool]
            Whether the extension is enabled

        fields : typing.Optional[typing.Sequence[Field]]
            Array of editable fields in the extension

        implementation : typing.Optional[Implementation]

        name : typing.Optional[str]
            Name of the extension

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Extension
            Return the updated extension

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.extensions.update_extension(
                extension_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_extension(
            extension_id,
            archived=archived,
            description=description,
            edit_url=edit_url,
            enabled=enabled,
            fields=fields,
            implementation=implementation,
            name=name,
            request_options=request_options,
        )
        return _response.data
