

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dataset_response import DatasetResponse
from ..types.dataset_stats import DatasetStats
from ..types.page_dataset_response import PageDatasetResponse
from ..types.search_engine import SearchEngine
from .raw_client import AsyncRawDatasetsClient, RawDatasetsClient


OMIT = typing.cast(typing.Any, ...)


class DatasetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatasetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatasetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatasetsClient
        """
        return self._raw_client

    def list_datasets(
        self,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDatasetResponse:
        """
        Retrieve a paginated list of datasets for the authenticated user.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageDatasetResponse
            Successfully retrieved datasets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.list_datasets()
        """
        _response = self._raw_client.list_datasets(page=page, size=size, request_options=request_options)
        return _response.data

    def create_dataset(
        self,
        *,
        name: str,
        keywords: typing.Sequence[str],
        description: typing.Optional[str] = OMIT,
        max_images: typing.Optional[int] = OMIT,
        search_engines: typing.Optional[typing.Sequence[SearchEngine]] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetResponse:
        """
        Create a new dataset with configuration for image collection.

        Parameters
        ----------
        name : str
            Dataset name (alphanumeric, spaces, hyphens, underscores only)

        keywords : typing.Sequence[str]
            Search keywords

        description : typing.Optional[str]
            Dataset description

        max_images : typing.Optional[int]
            Maximum number of images to collect

        search_engines : typing.Optional[typing.Sequence[SearchEngine]]
            Search engines to use

        project_id : typing.Optional[int]
            Project ID (uses user's default project if not provided)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Dataset created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.create_dataset(
            name="My Dataset",
            keywords=["cats", "dogs"],
        )
        """
        _response = self._raw_client.create_dataset(
            name=name,
            keywords=keywords,
            description=description,
            max_images=max_images,
            search_engines=search_engines,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def get_dataset_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> DatasetStats:
        """
        Retrieve aggregate statistics across all datasets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetStats
            Successfully retrieved statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.get_dataset_stats()
        """
        _response = self._raw_client.get_dataset_stats(request_options=request_options)
        return _response.data

    def get_dataset(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Retrieve detailed information about a specific dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Successfully retrieved dataset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.get_dataset(
            dataset_id=1,
        )
        """
        _response = self._raw_client.get_dataset(dataset_id, request_options=request_options)
        return _response.data

    def update_dataset(
        self,
        dataset_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetResponse:
        """
        Update dataset configuration and metadata.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        name : typing.Optional[str]
            Updated dataset name

        description : typing.Optional[str]
            Updated dataset description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Dataset updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.update_dataset(
            dataset_id=1,
        )
        """
        _response = self._raw_client.update_dataset(
            dataset_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def delete_dataset(self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently delete a dataset and all associated images.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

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
        client.datasets.delete_dataset(
            dataset_id=1,
        )
        """
        _response = self._raw_client.delete_dataset(dataset_id, request_options=request_options)
        return _response.data

    def start_dataset_build(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Start building/processing a dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Build started successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.start_dataset_build(
            dataset_id=1,
        )
        """
        _response = self._raw_client.start_dataset_build(dataset_id, request_options=request_options)
        return _response.data

    def get_dataset_build_status(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Get current build status and progress for a dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Successfully retrieved build status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.get_dataset_build_status(
            dataset_id=1,
        )
        """
        _response = self._raw_client.get_dataset_build_status(dataset_id, request_options=request_options)
        return _response.data

    def generate_dataset_download_link(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Generate a temporary download link for a completed dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Download link generated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.generate_dataset_download_link(
            dataset_id=1,
        )
        """
        _response = self._raw_client.generate_dataset_download_link(dataset_id, request_options=request_options)
        return _response.data

    def cancel_dataset_build(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Cancel an ongoing dataset build process.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Build cancelled successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.cancel_dataset_build(
            dataset_id=1,
        )
        """
        _response = self._raw_client.cancel_dataset_build(dataset_id, request_options=request_options)
        return _response.data


class AsyncDatasetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatasetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatasetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatasetsClient
        """
        return self._raw_client

    async def list_datasets(
        self,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDatasetResponse:
        """
        Retrieve a paginated list of datasets for the authenticated user.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageDatasetResponse
            Successfully retrieved datasets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.list_datasets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_datasets(page=page, size=size, request_options=request_options)
        return _response.data

    async def create_dataset(
        self,
        *,
        name: str,
        keywords: typing.Sequence[str],
        description: typing.Optional[str] = OMIT,
        max_images: typing.Optional[int] = OMIT,
        search_engines: typing.Optional[typing.Sequence[SearchEngine]] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetResponse:
        """
        Create a new dataset with configuration for image collection.

        Parameters
        ----------
        name : str
            Dataset name (alphanumeric, spaces, hyphens, underscores only)

        keywords : typing.Sequence[str]
            Search keywords

        description : typing.Optional[str]
            Dataset description

        max_images : typing.Optional[int]
            Maximum number of images to collect

        search_engines : typing.Optional[typing.Sequence[SearchEngine]]
            Search engines to use

        project_id : typing.Optional[int]
            Project ID (uses user's default project if not provided)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Dataset created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.create_dataset(
                name="My Dataset",
                keywords=["cats", "dogs"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dataset(
            name=name,
            keywords=keywords,
            description=description,
            max_images=max_images,
            search_engines=search_engines,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def get_dataset_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> DatasetStats:
        """
        Retrieve aggregate statistics across all datasets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetStats
            Successfully retrieved statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.get_dataset_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dataset_stats(request_options=request_options)
        return _response.data

    async def get_dataset(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Retrieve detailed information about a specific dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Successfully retrieved dataset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.get_dataset(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dataset(dataset_id, request_options=request_options)
        return _response.data

    async def update_dataset(
        self,
        dataset_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetResponse:
        """
        Update dataset configuration and metadata.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        name : typing.Optional[str]
            Updated dataset name

        description : typing.Optional[str]
            Updated dataset description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Dataset updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.update_dataset(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dataset(
            dataset_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def delete_dataset(self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently delete a dataset and all associated images.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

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
            await client.datasets.delete_dataset(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dataset(dataset_id, request_options=request_options)
        return _response.data

    async def start_dataset_build(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Start building/processing a dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Build started successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.start_dataset_build(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_dataset_build(dataset_id, request_options=request_options)
        return _response.data

    async def get_dataset_build_status(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Get current build status and progress for a dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Successfully retrieved build status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.get_dataset_build_status(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dataset_build_status(dataset_id, request_options=request_options)
        return _response.data

    async def generate_dataset_download_link(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Generate a temporary download link for a completed dataset.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Download link generated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.generate_dataset_download_link(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_dataset_download_link(dataset_id, request_options=request_options)
        return _response.data

    async def cancel_dataset_build(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetResponse:
        """
        Cancel an ongoing dataset build process.

        Parameters
        ----------
        dataset_id : int
            Unique identifier for the dataset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetResponse
            Build cancelled successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.cancel_dataset_build(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_dataset_build(dataset_id, request_options=request_options)
        return _response.data
