

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.file import File
from ..types.flow_api_schemas_upload_file_response import FlowApiSchemasUploadFileResponse
from ..types.flow_api_v1schemas_upload_file_response import FlowApiV1SchemasUploadFileResponse
from .raw_client import AsyncRawFilesClient, RawFilesClient


OMIT = typing.cast(typing.Any, ...)


class FilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFilesClient
        """
        return self._raw_client

    def upload_file(
        self, flow_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiV1SchemasUploadFileResponse:
        """
        Parameters
        ----------
        flow_id : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowApiV1SchemasUploadFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.upload_file(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.upload_file(flow_id, file=file, request_options=request_options)
        return _response.data

    def download_file(
        self,
        file_id: str,
        *,
        return_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Download a file by its ID or return its content as a string/bytes.

        Args:
            file_id: UUID of the file.
            current_user: Authenticated user.
            session: Database session.
            storage_service: File storage service.
            return_content: If True, return raw content (str) instead of StreamingResponse.

        Returns:
            StreamingResponse for client downloads or str for internal use.

        Parameters
        ----------
        file_id : str

        return_content : typing.Optional[bool]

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
        client.files.download_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.download_file(
            file_id, return_content=return_content, request_options=request_options
        )
        return _response.data

    def download_image(
        self, flow_id: str, file_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        flow_id : str

        file_name : str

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
        client.files.download_image(
            flow_id="flow_id",
            file_name="file_name",
        )
        """
        _response = self._raw_client.download_image(flow_id, file_name, request_options=request_options)
        return _response.data

    def download_profile_picture(
        self, folder_name: str, file_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        folder_name : str

        file_name : str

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
        client.files.download_profile_picture(
            folder_name="folder_name",
            file_name="file_name",
        )
        """
        _response = self._raw_client.download_profile_picture(folder_name, file_name, request_options=request_options)
        return _response.data

    def list_profile_pictures(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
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
        client.files.list_profile_pictures()
        """
        _response = self._raw_client.list_profile_pictures(request_options=request_options)
        return _response.data

    def list_files(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[File]:
        """
        List the files available to the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[File]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.list_files()
        """
        _response = self._raw_client.list_files(request_options=request_options)
        return _response.data

    def delete_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete a file by its ID.

        Parameters
        ----------
        file_id : str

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
        client.files.delete_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.delete_file(file_id, request_options=request_options)
        return _response.data

    def upload_user_file(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiSchemasUploadFileResponse:
        """
        Upload a file for the current user and track it in the database.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowApiSchemasUploadFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.upload_user_file()
        """
        _response = self._raw_client.upload_user_file(file=file, request_options=request_options)
        return _response.data

    def delete_all_files(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete all files for the current user.

        Parameters
        ----------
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
        client.files.delete_all_files()
        """
        _response = self._raw_client.delete_all_files(request_options=request_options)
        return _response.data

    def download_files_batch(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download multiple files as a zip file by their IDs.

        Parameters
        ----------
        request : typing.Sequence[str]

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
        client.files.download_files_batch(
            request=["string"],
        )
        """
        _response = self._raw_client.download_files_batch(request=request, request_options=request_options)
        return _response.data

    def delete_files_batch(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete multiple files by their IDs.

        Parameters
        ----------
        request : typing.Sequence[str]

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
        client.files.delete_files_batch(
            request=["string"],
        )
        """
        _response = self._raw_client.delete_files_batch(request=request, request_options=request_options)
        return _response.data

    def edit_file_name(
        self, file_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiSchemasUploadFileResponse:
        """
        Edit the name of a file by its ID.

        Parameters
        ----------
        file_id : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowApiSchemasUploadFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.edit_file_name(
            file_id="file_id",
            name="name",
        )
        """
        _response = self._raw_client.edit_file_name(file_id, name=name, request_options=request_options)
        return _response.data


class AsyncFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFilesClient
        """
        return self._raw_client

    async def upload_file(
        self, flow_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiV1SchemasUploadFileResponse:
        """
        Parameters
        ----------
        flow_id : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowApiV1SchemasUploadFileResponse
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
            await client.files.upload_file(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file(flow_id, file=file, request_options=request_options)
        return _response.data

    async def download_file(
        self,
        file_id: str,
        *,
        return_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Download a file by its ID or return its content as a string/bytes.

        Args:
            file_id: UUID of the file.
            current_user: Authenticated user.
            session: Database session.
            storage_service: File storage service.
            return_content: If True, return raw content (str) instead of StreamingResponse.

        Returns:
            StreamingResponse for client downloads or str for internal use.

        Parameters
        ----------
        file_id : str

        return_content : typing.Optional[bool]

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
            await client.files.download_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_file(
            file_id, return_content=return_content, request_options=request_options
        )
        return _response.data

    async def download_image(
        self, flow_id: str, file_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        flow_id : str

        file_name : str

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
            await client.files.download_image(
                flow_id="flow_id",
                file_name="file_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_image(flow_id, file_name, request_options=request_options)
        return _response.data

    async def download_profile_picture(
        self, folder_name: str, file_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        folder_name : str

        file_name : str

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
            await client.files.download_profile_picture(
                folder_name="folder_name",
                file_name="file_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_profile_picture(
            folder_name, file_name, request_options=request_options
        )
        return _response.data

    async def list_profile_pictures(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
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
            await client.files.list_profile_pictures()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_profile_pictures(request_options=request_options)
        return _response.data

    async def list_files(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[File]:
        """
        List the files available to the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[File]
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
            await client.files.list_files()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_files(request_options=request_options)
        return _response.data

    async def delete_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete a file by its ID.

        Parameters
        ----------
        file_id : str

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
            await client.files.delete_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_file(file_id, request_options=request_options)
        return _response.data

    async def upload_user_file(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiSchemasUploadFileResponse:
        """
        Upload a file for the current user and track it in the database.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowApiSchemasUploadFileResponse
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
            await client.files.upload_user_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_user_file(file=file, request_options=request_options)
        return _response.data

    async def delete_all_files(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete all files for the current user.

        Parameters
        ----------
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
            await client.files.delete_all_files()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_all_files(request_options=request_options)
        return _response.data

    async def download_files_batch(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download multiple files as a zip file by their IDs.

        Parameters
        ----------
        request : typing.Sequence[str]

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
            await client.files.download_files_batch(
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_files_batch(request=request, request_options=request_options)
        return _response.data

    async def delete_files_batch(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete multiple files by their IDs.

        Parameters
        ----------
        request : typing.Sequence[str]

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
            await client.files.delete_files_batch(
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_files_batch(request=request, request_options=request_options)
        return _response.data

    async def edit_file_name(
        self, file_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiSchemasUploadFileResponse:
        """
        Edit the name of a file by its ID.

        Parameters
        ----------
        file_id : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowApiSchemasUploadFileResponse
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
            await client.files.edit_file_name(
                file_id="file_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_file_name(file_id, name=name, request_options=request_options)
        return _response.data
