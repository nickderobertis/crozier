

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.flow_read import FlowRead
from ..types.folder_read import FolderRead
from .raw_client import AsyncRawFoldersClient, RawFoldersClient
from .types.read_folder_redirect_api_v1folders_folder_id_get_response import (
    ReadFolderRedirectApiV1FoldersFolderIdGetResponse,
)


class FoldersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFoldersClient
        """
        return self._raw_client

    def read_folders_redirect(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderRead]:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.read_folders_redirect()
        """
        _response = self._raw_client.read_folders_redirect(request_options=request_options)
        return _response.data

    def create_folder_redirect(self, *, request_options: typing.Optional[RequestOptions] = None) -> FolderRead:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.create_folder_redirect()
        """
        _response = self._raw_client.create_folder_redirect(request_options=request_options)
        return _response.data

    def read_folder_redirect(
        self,
        folder_id: str,
        *,
        is_component: typing.Optional[bool] = None,
        is_flow: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadFolderRedirectApiV1FoldersFolderIdGetResponse:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        is_component : typing.Optional[bool]

        is_flow : typing.Optional[bool]

        search : typing.Optional[str]

        page : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadFolderRedirectApiV1FoldersFolderIdGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.read_folder_redirect(
            folder_id="folder_id",
        )
        """
        _response = self._raw_client.read_folder_redirect(
            folder_id,
            is_component=is_component,
            is_flow=is_flow,
            search=search,
            page=page,
            size=size,
            request_options=request_options,
        )
        return _response.data

    def delete_folder_redirect(
        self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.delete_folder_redirect(
            folder_id="folder_id",
        )
        """
        _response = self._raw_client.delete_folder_redirect(folder_id, request_options=request_options)
        return _response.data

    def update_folder_redirect(
        self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FolderRead:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.update_folder_redirect(
            folder_id="folder_id",
        )
        """
        _response = self._raw_client.update_folder_redirect(folder_id, request_options=request_options)
        return _response.data

    def download_file_redirect(
        self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.download_file_redirect(
            folder_id="folder_id",
        )
        """
        _response = self._raw_client.download_file_redirect(folder_id, request_options=request_options)
        return _response.data

    def upload_file_redirect(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[FlowRead]:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.folders.upload_file_redirect()
        """
        _response = self._raw_client.upload_file_redirect(request_options=request_options)
        return _response.data


class AsyncFoldersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFoldersClient
        """
        return self._raw_client

    async def read_folders_redirect(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderRead]:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.read_folders_redirect()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_folders_redirect(request_options=request_options)
        return _response.data

    async def create_folder_redirect(self, *, request_options: typing.Optional[RequestOptions] = None) -> FolderRead:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.create_folder_redirect()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_folder_redirect(request_options=request_options)
        return _response.data

    async def read_folder_redirect(
        self,
        folder_id: str,
        *,
        is_component: typing.Optional[bool] = None,
        is_flow: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadFolderRedirectApiV1FoldersFolderIdGetResponse:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        is_component : typing.Optional[bool]

        is_flow : typing.Optional[bool]

        search : typing.Optional[str]

        page : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadFolderRedirectApiV1FoldersFolderIdGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.read_folder_redirect(
                folder_id="folder_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_folder_redirect(
            folder_id,
            is_component=is_component,
            is_flow=is_flow,
            search=search,
            page=page,
            size=size,
            request_options=request_options,
        )
        return _response.data

    async def delete_folder_redirect(
        self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.delete_folder_redirect(
                folder_id="folder_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_folder_redirect(folder_id, request_options=request_options)
        return _response.data

    async def update_folder_redirect(
        self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FolderRead:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.update_folder_redirect(
                folder_id="folder_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_folder_redirect(folder_id, request_options=request_options)
        return _response.data

    async def download_file_redirect(
        self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        folder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.download_file_redirect(
                folder_id="folder_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_file_redirect(folder_id, request_options=request_options)
        return _response.data

    async def upload_file_redirect(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FlowRead]:
        """
        Redirect to the projects endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.folders.upload_file_redirect()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_redirect(request_options=request_options)
        return _response.data
