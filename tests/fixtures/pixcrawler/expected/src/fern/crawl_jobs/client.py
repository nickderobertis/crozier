

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.crawl_job_progress import CrawlJobProgress
from ..types.crawl_job_response import CrawlJobResponse
from ..types.job_log_entry import JobLogEntry
from ..types.job_start_response import JobStartResponse
from ..types.job_stop_response import JobStopResponse
from ..types.page_crawl_job_response import PageCrawlJobResponse
from .raw_client import AsyncRawCrawlJobsClient, RawCrawlJobsClient


OMIT = typing.cast(typing.Any, ...)


class CrawlJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCrawlJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCrawlJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCrawlJobsClient
        """
        return self._raw_client

    def list_crawl_jobs(
        self,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageCrawlJobResponse:
        """
        Retrieve a paginated list of crawl jobs for the authenticated user.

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
        PageCrawlJobResponse
            Successfully retrieved crawl jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.list_crawl_jobs()
        """
        _response = self._raw_client.list_crawl_jobs(page=page, size=size, request_options=request_options)
        return _response.data

    def create_crawl_job(
        self,
        *,
        project_id: int,
        name: str,
        keywords: typing.Sequence[str],
        max_images: typing.Optional[int] = OMIT,
        sources: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CrawlJobResponse:
        """
        Create a new image crawling job and start execution in background.

        Parameters
        ----------
        project_id : int
            Project ID

        name : str
            Job name (alphanumeric, spaces, hyphens, underscores only)

        keywords : typing.Sequence[str]
            List of search keywords

        max_images : typing.Optional[int]
            Maximum number of images to collect

        sources : typing.Optional[typing.Sequence[str]]
            Image sources to use

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobResponse
            Crawl job created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.create_crawl_job(
            project_id=1,
            name="Animal Photos Job",
            keywords=["cat", "dog", "bird"],
        )
        """
        _response = self._raw_client.create_crawl_job(
            project_id=project_id,
            name=name,
            keywords=keywords,
            max_images=max_images,
            sources=sources,
            request_options=request_options,
        )
        return _response.data

    def get_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CrawlJobResponse:
        """
        Retrieve detailed information about a specific crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobResponse
            Successfully retrieved crawl job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.get_crawl_job(
            job_id=1,
        )
        """
        _response = self._raw_client.get_crawl_job(job_id, request_options=request_options)
        return _response.data

    def start_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStartResponse:
        """
        Start a pending crawl job by dispatching Celery tasks.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStartResponse
            Job started successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.start_crawl_job(
            job_id=1,
        )
        """
        _response = self._raw_client.start_crawl_job(job_id, request_options=request_options)
        return _response.data

    def cancel_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStopResponse:
        """
        Cancel a running or pending crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStopResponse
            Job cancelled successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.cancel_crawl_job(
            job_id=1,
        )
        """
        _response = self._raw_client.cancel_crawl_job(job_id, request_options=request_options)
        return _response.data

    def retry_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CrawlJobResponse:
        """
        Retry a failed or cancelled crawl job from the beginning.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobResponse
            Job retry initiated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.retry_crawl_job(
            job_id=1,
        )
        """
        _response = self._raw_client.retry_crawl_job(job_id, request_options=request_options)
        return _response.data

    def get_crawl_job_logs(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[JobLogEntry]:
        """
        Retrieve activity logs for a specific crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[JobLogEntry]
            Successfully retrieved job logs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.get_crawl_job_logs(
            job_id=1,
        )
        """
        _response = self._raw_client.get_crawl_job_logs(job_id, request_options=request_options)
        return _response.data

    def get_crawl_job_progress(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CrawlJobProgress:
        """
        Get real-time progress updates for a running crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobProgress
            Successfully retrieved job progress

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.crawl_jobs.get_crawl_job_progress(
            job_id=1,
        )
        """
        _response = self._raw_client.get_crawl_job_progress(job_id, request_options=request_options)
        return _response.data


class AsyncCrawlJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCrawlJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCrawlJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCrawlJobsClient
        """
        return self._raw_client

    async def list_crawl_jobs(
        self,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageCrawlJobResponse:
        """
        Retrieve a paginated list of crawl jobs for the authenticated user.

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
        PageCrawlJobResponse
            Successfully retrieved crawl jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.list_crawl_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_crawl_jobs(page=page, size=size, request_options=request_options)
        return _response.data

    async def create_crawl_job(
        self,
        *,
        project_id: int,
        name: str,
        keywords: typing.Sequence[str],
        max_images: typing.Optional[int] = OMIT,
        sources: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CrawlJobResponse:
        """
        Create a new image crawling job and start execution in background.

        Parameters
        ----------
        project_id : int
            Project ID

        name : str
            Job name (alphanumeric, spaces, hyphens, underscores only)

        keywords : typing.Sequence[str]
            List of search keywords

        max_images : typing.Optional[int]
            Maximum number of images to collect

        sources : typing.Optional[typing.Sequence[str]]
            Image sources to use

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobResponse
            Crawl job created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.create_crawl_job(
                project_id=1,
                name="Animal Photos Job",
                keywords=["cat", "dog", "bird"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_crawl_job(
            project_id=project_id,
            name=name,
            keywords=keywords,
            max_images=max_images,
            sources=sources,
            request_options=request_options,
        )
        return _response.data

    async def get_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CrawlJobResponse:
        """
        Retrieve detailed information about a specific crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobResponse
            Successfully retrieved crawl job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.get_crawl_job(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_crawl_job(job_id, request_options=request_options)
        return _response.data

    async def start_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStartResponse:
        """
        Start a pending crawl job by dispatching Celery tasks.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStartResponse
            Job started successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.start_crawl_job(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_crawl_job(job_id, request_options=request_options)
        return _response.data

    async def cancel_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStopResponse:
        """
        Cancel a running or pending crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStopResponse
            Job cancelled successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.cancel_crawl_job(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_crawl_job(job_id, request_options=request_options)
        return _response.data

    async def retry_crawl_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CrawlJobResponse:
        """
        Retry a failed or cancelled crawl job from the beginning.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobResponse
            Job retry initiated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.retry_crawl_job(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_crawl_job(job_id, request_options=request_options)
        return _response.data

    async def get_crawl_job_logs(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[JobLogEntry]:
        """
        Retrieve activity logs for a specific crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[JobLogEntry]
            Successfully retrieved job logs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.get_crawl_job_logs(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_crawl_job_logs(job_id, request_options=request_options)
        return _response.data

    async def get_crawl_job_progress(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CrawlJobProgress:
        """
        Get real-time progress updates for a running crawl job.

        Parameters
        ----------
        job_id : int
            Unique identifier for the crawl job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CrawlJobProgress
            Successfully retrieved job progress

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.crawl_jobs.get_crawl_job_progress(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_crawl_job_progress(job_id, request_options=request_options)
        return _response.data
