

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.complete_part import CompletePart
from ..types.complete_upload_response import CompleteUploadResponse
from ..types.create_upload_response import CreateUploadResponse
from ..types.pending_upload import PendingUpload
from ..types.provider_part import ProviderPart
from ..types.sign_part_response import SignPartResponse
from ..types.upload_metadata import UploadMetadata
from ..types.upload_result import UploadResult
from ..types.user_public import UserPublic
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.export_data_response_item import ExportDataResponseItem
from .types.process_user_response_item import ProcessUserResponseItem
from .types.upload_progress_response_item import UploadProgressResponseItem


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def create_demo(self, *, request_options: typing.Optional[RequestOptions] = None) -> UploadResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.create_demo()
        """
        _response = self._raw_client.create_demo(request_options=request_options)
        return _response.data

    def delete_demo(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.delete_demo()
        """
        _response = self._raw_client.delete_demo(request_options=request_options)
        return _response.data

    def process_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.List[ProcessUserResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[ProcessUserResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.users.process_user()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.process_user(request_options=request_options) as r:
            yield from r.data

    def export_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.List[ExportDataResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[ExportDataResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.users.export_data()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.export_data(request_options=request_options) as r:
            yield from r.data

    def download_export(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        token : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.download_export(
            token="token",
        )
        """
        _response = self._raw_client.download_export(token, request_options=request_options)
        return _response.data

    def read_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserPublic:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPublic
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.read_user()
        """
        _response = self._raw_client.read_user(request_options=request_options)
        return _response.data

    def delete_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.delete_user()
        """
        _response = self._raw_client.delete_user(request_options=request_options)
        return _response.data

    def update_user(
        self,
        *,
        first_name: typing.Optional[str] = OMIT,
        locale: typing.Optional[str] = OMIT,
        unit_is_km: typing.Optional[bool] = OMIT,
        temperature_is_celsius: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserPublic:
        """
        Parameters
        ----------
        first_name : typing.Optional[str]

        locale : typing.Optional[str]

        unit_is_km : typing.Optional[bool]

        temperature_is_celsius : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPublic
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.update_user()
        """
        _response = self._raw_client.update_user(
            first_name=first_name,
            locale=locale,
            unit_is_km=unit_is_km,
            temperature_is_celsius=temperature_is_celsius,
            request_options=request_options,
        )
        return _response.data

    def create_upload(
        self,
        *,
        filename: str,
        type: str,
        metadata: UploadMetadata,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUploadResponse:
        """
        Parameters
        ----------
        filename : str

        type : str

        metadata : UploadMetadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUploadResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, UploadMetadata

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.create_upload(
            filename="filename",
            type="type",
            metadata=UploadMetadata(
                size_bytes=1,
            ),
        )
        """
        _response = self._raw_client.create_upload(
            filename=filename, type=type, metadata=metadata, request_options=request_options
        )
        return _response.data

    def sign_part(
        self, upload_id: str, part_number: int, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SignPartResponse:
        """
        Parameters
        ----------
        upload_id : str

        part_number : int

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignPartResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.sign_part(
            upload_id="upload_id",
            part_number=1,
            key="key",
        )
        """
        _response = self._raw_client.sign_part(upload_id, part_number, key=key, request_options=request_options)
        return _response.data

    def list_parts(
        self, upload_id: str, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProviderPart]:
        """
        Parameters
        ----------
        upload_id : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProviderPart]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.list_parts(
            upload_id="upload_id",
            key="key",
        )
        """
        _response = self._raw_client.list_parts(upload_id, key=key, request_options=request_options)
        return _response.data

    def abort_upload(
        self, upload_id: str, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        upload_id : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.abort_upload(
            upload_id="upload_id",
            key="key",
        )
        """
        _response = self._raw_client.abort_upload(upload_id, key=key, request_options=request_options)
        return _response.data

    def complete_upload(
        self,
        upload_id: str,
        *,
        key: str,
        parts: typing.Sequence[CompletePart],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CompleteUploadResponse:
        """
        Parameters
        ----------
        upload_id : str

        key : str

        parts : typing.Sequence[CompletePart]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompleteUploadResponse
            Successful Response

        Examples
        --------
        from fern import CompletePart, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.complete_upload(
            upload_id="upload_id",
            key="key",
            parts=[
                CompletePart(
                    part_number=1,
                    e_tag="ETag",
                )
            ],
        )
        """
        _response = self._raw_client.complete_upload(upload_id, key=key, parts=parts, request_options=request_options)
        return _response.data

    def pending_upload(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[PendingUpload]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[PendingUpload]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.pending_upload()
        """
        _response = self._raw_client.pending_upload(request_options=request_options)
        return _response.data

    def select_upload_trips(
        self, upload_id: str, *, trip_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        upload_id : str

        trip_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.select_upload_trips(
            upload_id="upload_id",
            trip_ids=["trip_ids"],
        )
        """
        _response = self._raw_client.select_upload_trips(upload_id, trip_ids=trip_ids, request_options=request_options)
        return _response.data

    def upload_progress(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.List[UploadProgressResponseItem]]:
        """
        Parameters
        ----------
        upload_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[UploadProgressResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.users.upload_progress(
            upload_id="upload_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.upload_progress(upload_id, request_options=request_options) as r:
            yield from r.data

    def complete_ingestion(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadResult:
        """
        Parameters
        ----------
        upload_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.complete_ingestion(
            upload_id="upload_id",
        )
        """
        _response = self._raw_client.complete_ingestion(upload_id, request_options=request_options)
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def create_demo(self, *, request_options: typing.Optional[RequestOptions] = None) -> UploadResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.create_demo()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_demo(request_options=request_options)
        return _response.data

    async def delete_demo(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.delete_demo()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_demo(request_options=request_options)
        return _response.data

    async def process_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.List[ProcessUserResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[ProcessUserResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.users.process_user()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.process_user(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def export_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.List[ExportDataResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[ExportDataResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.users.export_data()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.export_data(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def download_export(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        token : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.download_export(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_export(token, request_options=request_options)
        return _response.data

    async def read_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserPublic:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPublic
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.read_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_user(request_options=request_options)
        return _response.data

    async def delete_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.delete_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(request_options=request_options)
        return _response.data

    async def update_user(
        self,
        *,
        first_name: typing.Optional[str] = OMIT,
        locale: typing.Optional[str] = OMIT,
        unit_is_km: typing.Optional[bool] = OMIT,
        temperature_is_celsius: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserPublic:
        """
        Parameters
        ----------
        first_name : typing.Optional[str]

        locale : typing.Optional[str]

        unit_is_km : typing.Optional[bool]

        temperature_is_celsius : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPublic
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.update_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            first_name=first_name,
            locale=locale,
            unit_is_km=unit_is_km,
            temperature_is_celsius=temperature_is_celsius,
            request_options=request_options,
        )
        return _response.data

    async def create_upload(
        self,
        *,
        filename: str,
        type: str,
        metadata: UploadMetadata,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUploadResponse:
        """
        Parameters
        ----------
        filename : str

        type : str

        metadata : UploadMetadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUploadResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UploadMetadata

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.create_upload(
                filename="filename",
                type="type",
                metadata=UploadMetadata(
                    size_bytes=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_upload(
            filename=filename, type=type, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def sign_part(
        self, upload_id: str, part_number: int, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SignPartResponse:
        """
        Parameters
        ----------
        upload_id : str

        part_number : int

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignPartResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.sign_part(
                upload_id="upload_id",
                part_number=1,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_part(upload_id, part_number, key=key, request_options=request_options)
        return _response.data

    async def list_parts(
        self, upload_id: str, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProviderPart]:
        """
        Parameters
        ----------
        upload_id : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProviderPart]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.list_parts(
                upload_id="upload_id",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_parts(upload_id, key=key, request_options=request_options)
        return _response.data

    async def abort_upload(
        self, upload_id: str, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        upload_id : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.abort_upload(
                upload_id="upload_id",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.abort_upload(upload_id, key=key, request_options=request_options)
        return _response.data

    async def complete_upload(
        self,
        upload_id: str,
        *,
        key: str,
        parts: typing.Sequence[CompletePart],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CompleteUploadResponse:
        """
        Parameters
        ----------
        upload_id : str

        key : str

        parts : typing.Sequence[CompletePart]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompleteUploadResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CompletePart

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.complete_upload(
                upload_id="upload_id",
                key="key",
                parts=[
                    CompletePart(
                        part_number=1,
                        e_tag="ETag",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_upload(
            upload_id, key=key, parts=parts, request_options=request_options
        )
        return _response.data

    async def pending_upload(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[PendingUpload]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[PendingUpload]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.pending_upload()


        asyncio.run(main())
        """
        _response = await self._raw_client.pending_upload(request_options=request_options)
        return _response.data

    async def select_upload_trips(
        self, upload_id: str, *, trip_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        upload_id : str

        trip_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.select_upload_trips(
                upload_id="upload_id",
                trip_ids=["trip_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.select_upload_trips(
            upload_id, trip_ids=trip_ids, request_options=request_options
        )
        return _response.data

    async def upload_progress(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.List[UploadProgressResponseItem]]:
        """
        Parameters
        ----------
        upload_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[UploadProgressResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.users.upload_progress(
                upload_id="upload_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.upload_progress(upload_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def complete_ingestion(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadResult:
        """
        Parameters
        ----------
        upload_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.complete_ingestion(
                upload_id="upload_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_ingestion(upload_id, request_options=request_options)
        return _response.data
