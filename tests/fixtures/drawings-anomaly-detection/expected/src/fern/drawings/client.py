

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.drawing_list_response import DrawingListResponse
from ..types.drawing_response import DrawingResponse
from ..types.expert_label import ExpertLabel
from .raw_client import AsyncRawDrawingsClient, RawDrawingsClient


OMIT = typing.cast(typing.Any, ...)


class DrawingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDrawingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDrawingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDrawingsClient
        """
        return self._raw_client

    def list_drawings(
        self,
        *,
        age_min: typing.Optional[float] = None,
        age_max: typing.Optional[float] = None,
        subject: typing.Optional[str] = None,
        expert_label: typing.Optional[ExpertLabel] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DrawingListResponse:
        """
        List drawings with optional filtering and pagination.

        Parameters
        ----------
        age_min : typing.Optional[float]

        age_max : typing.Optional[float]

        subject : typing.Optional[str]

        expert_label : typing.Optional[ExpertLabel]

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DrawingListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.list_drawings()
        """
        _response = self._raw_client.list_drawings(
            age_min=age_min,
            age_max=age_max,
            subject=subject,
            expert_label=expert_label,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def batch_upload_drawings(
        self, *, files: typing.List[core.File], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Upload multiple drawings in batch.

        This endpoint accepts multiple files and processes them in the background.
        Returns an upload ID for tracking progress.

        Parameters
        ----------
        files : typing.List[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.batch_upload_drawings()
        """
        _response = self._raw_client.batch_upload_drawings(files=files, request_options=request_options)
        return _response.data

    def get_drawing_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get statistics about stored drawings.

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

        client = FernApi()
        client.drawings.get_drawing_stats()
        """
        _response = self._raw_client.get_drawing_stats(request_options=request_options)
        return _response.data

    def upload_drawing(
        self,
        *,
        age_years: float,
        file: core.File,
        drawing_tool: typing.Optional[str] = OMIT,
        expert_label: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DrawingResponse:
        """
        Upload drawing with metadata.

        This endpoint accepts multipart form data with an image file and metadata.
        The image is validated, preprocessed, and stored along with the metadata.

        Parameters
        ----------
        age_years : float
            Child's age in years

        file : core.File
            See core.File for more documentation

        drawing_tool : typing.Optional[str]
            Drawing tool used

        expert_label : typing.Optional[str]
            Expert assessment

        prompt : typing.Optional[str]
            Drawing prompt

        subject : typing.Optional[str]
            Drawing subject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DrawingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.upload_drawing(
            age_years=1.1,
        )
        """
        _response = self._raw_client.upload_drawing(
            age_years=age_years,
            file=file,
            drawing_tool=drawing_tool,
            expert_label=expert_label,
            prompt=prompt,
            subject=subject,
            request_options=request_options,
        )
        return _response.data

    def get_upload_progress(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get upload progress for large file uploads.

        Parameters
        ----------
        upload_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.get_upload_progress(
            upload_id="upload_id",
        )
        """
        _response = self._raw_client.get_upload_progress(upload_id, request_options=request_options)
        return _response.data

    def get_drawing(
        self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DrawingResponse:
        """
        Retrieve drawing details by ID.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DrawingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.get_drawing(
            drawing_id=1,
        )
        """
        _response = self._raw_client.get_drawing(drawing_id, request_options=request_options)
        return _response.data

    def delete_drawing(self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete drawing and associated data.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.delete_drawing(
            drawing_id=1,
        )
        """
        _response = self._raw_client.delete_drawing(drawing_id, request_options=request_options)
        return _response.data

    def get_drawing_file(
        self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve the actual drawing file.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.drawings.get_drawing_file(
            drawing_id=1,
        )
        """
        _response = self._raw_client.get_drawing_file(drawing_id, request_options=request_options)
        return _response.data


class AsyncDrawingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDrawingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDrawingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDrawingsClient
        """
        return self._raw_client

    async def list_drawings(
        self,
        *,
        age_min: typing.Optional[float] = None,
        age_max: typing.Optional[float] = None,
        subject: typing.Optional[str] = None,
        expert_label: typing.Optional[ExpertLabel] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DrawingListResponse:
        """
        List drawings with optional filtering and pagination.

        Parameters
        ----------
        age_min : typing.Optional[float]

        age_max : typing.Optional[float]

        subject : typing.Optional[str]

        expert_label : typing.Optional[ExpertLabel]

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DrawingListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.list_drawings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_drawings(
            age_min=age_min,
            age_max=age_max,
            subject=subject,
            expert_label=expert_label,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def batch_upload_drawings(
        self, *, files: typing.List[core.File], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Upload multiple drawings in batch.

        This endpoint accepts multiple files and processes them in the background.
        Returns an upload ID for tracking progress.

        Parameters
        ----------
        files : typing.List[core.File]
            See core.File for more documentation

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.batch_upload_drawings()


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_upload_drawings(files=files, request_options=request_options)
        return _response.data

    async def get_drawing_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get statistics about stored drawings.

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.get_drawing_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_drawing_stats(request_options=request_options)
        return _response.data

    async def upload_drawing(
        self,
        *,
        age_years: float,
        file: core.File,
        drawing_tool: typing.Optional[str] = OMIT,
        expert_label: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DrawingResponse:
        """
        Upload drawing with metadata.

        This endpoint accepts multipart form data with an image file and metadata.
        The image is validated, preprocessed, and stored along with the metadata.

        Parameters
        ----------
        age_years : float
            Child's age in years

        file : core.File
            See core.File for more documentation

        drawing_tool : typing.Optional[str]
            Drawing tool used

        expert_label : typing.Optional[str]
            Expert assessment

        prompt : typing.Optional[str]
            Drawing prompt

        subject : typing.Optional[str]
            Drawing subject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DrawingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.upload_drawing(
                age_years=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_drawing(
            age_years=age_years,
            file=file,
            drawing_tool=drawing_tool,
            expert_label=expert_label,
            prompt=prompt,
            subject=subject,
            request_options=request_options,
        )
        return _response.data

    async def get_upload_progress(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get upload progress for large file uploads.

        Parameters
        ----------
        upload_id : str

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.get_upload_progress(
                upload_id="upload_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_upload_progress(upload_id, request_options=request_options)
        return _response.data

    async def get_drawing(
        self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DrawingResponse:
        """
        Retrieve drawing details by ID.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DrawingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.get_drawing(
                drawing_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_drawing(drawing_id, request_options=request_options)
        return _response.data

    async def delete_drawing(self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete drawing and associated data.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.delete_drawing(
                drawing_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_drawing(drawing_id, request_options=request_options)
        return _response.data

    async def get_drawing_file(
        self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve the actual drawing file.

        Parameters
        ----------
        drawing_id : int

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.drawings.get_drawing_file(
                drawing_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_drawing_file(drawing_id, request_options=request_options)
        return _response.data
