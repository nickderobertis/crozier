

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cluster_id import ClusterId
from ..types.job import Job
from ..types.job_logs_map import JobLogsMap
from ..types.job_metadata import JobMetadata
from ..types.job_outputs import JobOutputs
from ..types.job_status import JobStatus
from ..types.keyword_arguments import KeywordArguments
from ..types.long_truncated_str import LongTruncatedStr
from ..types.meta_value_type import MetaValueType
from ..types.one_page_study_port import OnePageStudyPort
from ..types.page_job import PageJob
from ..types.page_study import PageStudy
from ..types.short_truncated_str import ShortTruncatedStr
from ..types.study import Study
from .raw_client import AsyncRawStudiesClient, RawStudiesClient


OMIT = typing.cast(typing.Any, ...)


class StudiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStudiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStudiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStudiesClient
        """
        return self._raw_client

    def list_studies(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageStudy:
        """
        List all studies

        New in *version 0.5*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageStudy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.list_studies()
        """
        _response = self._raw_client.list_studies(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def get_study(self, study_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Study:
        """
        Get study by ID

        New in *version 0.5*

        Parameters
        ----------
        study_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Study
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.get_study(
            study_id="study_id",
        )
        """
        _response = self._raw_client.get_study(study_id, request_options=request_options)
        return _response.data

    def clone_study(
        self,
        study_id: str,
        *,
        hidden: typing.Optional[bool] = None,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        title: typing.Optional[ShortTruncatedStr] = OMIT,
        description: typing.Optional[LongTruncatedStr] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Study:
        """
        Parameters
        ----------
        study_id : str

        hidden : typing.Optional[bool]

        simcore_parent_project_uuid : typing.Optional[str]

        simcore_parent_node_id : typing.Optional[str]

        title : typing.Optional[ShortTruncatedStr]

        description : typing.Optional[LongTruncatedStr]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Study
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.clone_study(
            study_id="study_id",
        )
        """
        _response = self._raw_client.clone_study(
            study_id,
            hidden=hidden,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            title=title,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def list_study_ports(
        self, study_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnePageStudyPort:
        """
        Lists metadata on ports of a given study

        New in *version 0.5*

        Parameters
        ----------
        study_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnePageStudyPort
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.list_study_ports(
            study_id="study_id",
        )
        """
        _response = self._raw_client.list_study_ports(study_id, request_options=request_options)
        return _response.data

    def list_study_jobs(
        self,
        study_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageJob:
        """
        List of all jobs created for a given study (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        study_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageJob
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.list_study_jobs(
            study_id="study_id",
        )
        """
        _response = self._raw_client.list_study_jobs(
            study_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def create_study_job(
        self,
        study_id: str,
        *,
        values: KeywordArguments,
        hidden: typing.Optional[bool] = None,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        hidden -- if True (default) hides project from UI

        Parameters
        ----------
        study_id : str

        values : KeywordArguments

        hidden : typing.Optional[bool]

        simcore_parent_project_uuid : typing.Optional[str]

        simcore_parent_node_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Successful Response

        Examples
        --------
        from fern import FernApi, File

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.create_study_job(
            study_id="study_id",
            values={
                "enabled": True,
                "input_file": File(
                    id="0a3b2c56-dbcd-4871-b93b-d454b7883f9f",
                    filename="input.txt",
                ),
                "n": 55.0,
                "title": "Temperature",
                "x": 4.33,
            },
        )
        """
        _response = self._raw_client.create_study_job(
            study_id,
            values=values,
            hidden=hidden,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request_options=request_options,
        )
        return _response.data

    def get_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Gets a jobs for a given study

        New in *version 0.10-rc1*

        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.get_study_job(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    def delete_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing study job

        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.delete_study_job(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.delete_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    def start_study_job(
        self,
        study_id: str,
        job_id: str,
        *,
        cluster_id: typing.Optional[ClusterId] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobStatus:
        """
        Changed in *version 0.6*: Now responds with a 202 when successfully starting a computation

        Parameters
        ----------
        study_id : str

        job_id : str

        cluster_id : typing.Optional[ClusterId]
            Changed in *version 0.7*: query parameter `cluster_id` deprecated

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Job already started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.start_study_job(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.start_study_job(
            study_id, job_id, cluster_id=cluster_id, request_options=request_options
        )
        return _response.data

    def stop_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.stop_study_job(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.stop_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    def inspect_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.inspect_study_job(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.inspect_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    def get_study_job_outputs(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobOutputs:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobOutputs
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.get_study_job_outputs(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_study_job_outputs(study_id, job_id, request_options=request_options)
        return _response.data

    def get_study_job_output_logfile(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobLogsMap:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobLogsMap
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.get_study_job_output_logfile(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_study_job_output_logfile(study_id, job_id, request_options=request_options)
        return _response.data

    def get_study_job_custom_metadata(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobMetadata:
        """
        Get custom metadata from a study's job

        New in *version 0.7*

        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMetadata
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.get_study_job_custom_metadata(
            study_id="study_id",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_study_job_custom_metadata(study_id, job_id, request_options=request_options)
        return _response.data

    def replace_study_job_custom_metadata(
        self,
        study_id: str,
        job_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, MetaValueType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMetadata:
        """
        Changes custom metadata of a study's job

        New in *version 0.7*

        Parameters
        ----------
        study_id : str

        job_id : str

        metadata : typing.Optional[typing.Dict[str, MetaValueType]]
            Custom key-value map

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMetadata
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.studies.replace_study_job_custom_metadata(
            study_id="study_id",
            job_id="job_id",
            metadata={
                "bool": "true",
                "float": "3.14",
                "int": "42",
                "str": "hej med dig",
            },
        )
        """
        _response = self._raw_client.replace_study_job_custom_metadata(
            study_id, job_id, metadata=metadata, request_options=request_options
        )
        return _response.data


class AsyncStudiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStudiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStudiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStudiesClient
        """
        return self._raw_client

    async def list_studies(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageStudy:
        """
        List all studies

        New in *version 0.5*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageStudy
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.list_studies()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_studies(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    async def get_study(self, study_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Study:
        """
        Get study by ID

        New in *version 0.5*

        Parameters
        ----------
        study_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Study
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.get_study(
                study_id="study_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_study(study_id, request_options=request_options)
        return _response.data

    async def clone_study(
        self,
        study_id: str,
        *,
        hidden: typing.Optional[bool] = None,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        title: typing.Optional[ShortTruncatedStr] = OMIT,
        description: typing.Optional[LongTruncatedStr] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Study:
        """
        Parameters
        ----------
        study_id : str

        hidden : typing.Optional[bool]

        simcore_parent_project_uuid : typing.Optional[str]

        simcore_parent_node_id : typing.Optional[str]

        title : typing.Optional[ShortTruncatedStr]

        description : typing.Optional[LongTruncatedStr]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Study
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.clone_study(
                study_id="study_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clone_study(
            study_id,
            hidden=hidden,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            title=title,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def list_study_ports(
        self, study_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnePageStudyPort:
        """
        Lists metadata on ports of a given study

        New in *version 0.5*

        Parameters
        ----------
        study_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnePageStudyPort
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.list_study_ports(
                study_id="study_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_study_ports(study_id, request_options=request_options)
        return _response.data

    async def list_study_jobs(
        self,
        study_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageJob:
        """
        List of all jobs created for a given study (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        study_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageJob
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.list_study_jobs(
                study_id="study_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_study_jobs(
            study_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def create_study_job(
        self,
        study_id: str,
        *,
        values: KeywordArguments,
        hidden: typing.Optional[bool] = None,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        hidden -- if True (default) hides project from UI

        Parameters
        ----------
        study_id : str

        values : KeywordArguments

        hidden : typing.Optional[bool]

        simcore_parent_project_uuid : typing.Optional[str]

        simcore_parent_node_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, File

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.create_study_job(
                study_id="study_id",
                values={
                    "enabled": True,
                    "input_file": File(
                        id="0a3b2c56-dbcd-4871-b93b-d454b7883f9f",
                        filename="input.txt",
                    ),
                    "n": 55.0,
                    "title": "Temperature",
                    "x": 4.33,
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_study_job(
            study_id,
            values=values,
            hidden=hidden,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request_options=request_options,
        )
        return _response.data

    async def get_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Gets a jobs for a given study

        New in *version 0.10-rc1*

        Parameters
        ----------
        study_id : str

        job_id : str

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.get_study_job(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    async def delete_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing study job

        Parameters
        ----------
        study_id : str

        job_id : str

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.delete_study_job(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    async def start_study_job(
        self,
        study_id: str,
        job_id: str,
        *,
        cluster_id: typing.Optional[ClusterId] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobStatus:
        """
        Changed in *version 0.6*: Now responds with a 202 when successfully starting a computation

        Parameters
        ----------
        study_id : str

        job_id : str

        cluster_id : typing.Optional[ClusterId]
            Changed in *version 0.7*: query parameter `cluster_id` deprecated

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Job already started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.start_study_job(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_study_job(
            study_id, job_id, cluster_id=cluster_id, request_options=request_options
        )
        return _response.data

    async def stop_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.stop_study_job(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    async def inspect_study_job(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.inspect_study_job(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.inspect_study_job(study_id, job_id, request_options=request_options)
        return _response.data

    async def get_study_job_outputs(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobOutputs:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobOutputs
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.get_study_job_outputs(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_study_job_outputs(study_id, job_id, request_options=request_options)
        return _response.data

    async def get_study_job_output_logfile(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobLogsMap:
        """
        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobLogsMap
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.get_study_job_output_logfile(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_study_job_output_logfile(
            study_id, job_id, request_options=request_options
        )
        return _response.data

    async def get_study_job_custom_metadata(
        self, study_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobMetadata:
        """
        Get custom metadata from a study's job

        New in *version 0.7*

        Parameters
        ----------
        study_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMetadata
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.get_study_job_custom_metadata(
                study_id="study_id",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_study_job_custom_metadata(
            study_id, job_id, request_options=request_options
        )
        return _response.data

    async def replace_study_job_custom_metadata(
        self,
        study_id: str,
        job_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, MetaValueType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMetadata:
        """
        Changes custom metadata of a study's job

        New in *version 0.7*

        Parameters
        ----------
        study_id : str

        job_id : str

        metadata : typing.Optional[typing.Dict[str, MetaValueType]]
            Custom key-value map

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMetadata
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.studies.replace_study_job_custom_metadata(
                study_id="study_id",
                job_id="job_id",
                metadata={
                    "bool": "true",
                    "float": "3.14",
                    "int": "42",
                    "str": "hej med dig",
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.replace_study_job_custom_metadata(
            study_id, job_id, metadata=metadata, request_options=request_options
        )
        return _response.data
