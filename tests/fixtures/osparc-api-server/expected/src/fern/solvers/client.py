

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.batch_get_job_metadata_response import BatchGetJobMetadataResponse
from ..types.cluster_id import ClusterId
from ..types.job import Job
from ..types.job_encryption_inputs import JobEncryptionInputs
from ..types.job_id import JobId
from ..types.job_metadata import JobMetadata
from ..types.job_outputs import JobOutputs
from ..types.job_status import JobStatus
from ..types.keyword_arguments import KeywordArguments
from ..types.meta_value_type import MetaValueType
from ..types.one_page_solver_port import OnePageSolverPort
from ..types.page_job import PageJob
from ..types.page_solver import PageSolver
from ..types.pricing_unit_get_legacy import PricingUnitGetLegacy
from ..types.service_pricing_plan_get_legacy import ServicePricingPlanGetLegacy
from ..types.solver import Solver
from ..types.wallet_get_with_available_credits_legacy import WalletGetWithAvailableCreditsLegacy
from .raw_client import AsyncRawSolversClient, RawSolversClient


OMIT = typing.cast(typing.Any, ...)


class SolversClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSolversClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSolversClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSolversClient
        """
        return self._raw_client

    def list_solvers(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Solver]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /v0/solvers/page` instead.



        Lists all available solvers (latest version)

        New in *version 0.5*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Solver]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_solvers()
        """
        _response = self._raw_client.list_solvers(request_options=request_options)
        return _response.data

    def list_all_solvers_paginated(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        solver_id: typing.Optional[str] = None,
        version_display: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageSolver:
        """
        Lists all available solvers (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        solver_id : typing.Optional[str]
            Filter by solver ID pattern

        version_display : typing.Optional[str]
            Filter by version display pattern

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageSolver
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_all_solvers_paginated()
        """
        _response = self._raw_client.list_all_solvers_paginated(
            limit=limit,
            offset=offset,
            solver_id=solver_id,
            version_display=version_display,
            request_options=request_options,
        )
        return _response.data

    def list_solvers_releases(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Solver]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /v0/solvers/{solver_key}/releases/page` instead.



        Lists **all** released solvers (not just latest version)

        New in *version 0.5*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Solver]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_solvers_releases()
        """
        _response = self._raw_client.list_solvers_releases(request_options=request_options)
        return _response.data

    def get_solver(self, solver_key: str, *, request_options: typing.Optional[RequestOptions] = None) -> Solver:
        """
        Gets latest release of a solver

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Solver
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_solver(
            solver_key="solver_key",
        )
        """
        _response = self._raw_client.get_solver(solver_key, request_options=request_options)
        return _response.data

    def list_solver_releases(
        self, solver_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Solver]:
        """
        Lists all releases of a given (one) solver

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Solver]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_solver_releases(
            solver_key="solver_key",
        )
        """
        _response = self._raw_client.list_solver_releases(solver_key, request_options=request_options)
        return _response.data

    def list_solver_releases_paginated(
        self,
        solver_key: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageSolver:
        """
        Lists all releases of a give solver (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        solver_key : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageSolver
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_solver_releases_paginated(
            solver_key="solver_key",
        )
        """
        _response = self._raw_client.list_solver_releases_paginated(
            solver_key, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def get_solver_release(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Solver:
        """
        Gets a specific release of a solver

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Solver
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_solver_release(
            solver_key="solver_key",
            version="version",
        )
        """
        _response = self._raw_client.get_solver_release(solver_key, version, request_options=request_options)
        return _response.data

    def list_solver_ports(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnePageSolverPort:
        """
        Lists inputs and outputs of a given solver

        New in *version 0.5*

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnePageSolverPort
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_solver_ports(
            solver_key="solver_key",
            version="version",
        )
        """
        _response = self._raw_client.list_solver_ports(solver_key, version, request_options=request_options)
        return _response.data

    def get_solver_pricing_plan(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServicePricingPlanGetLegacy:
        """
        Gets solver pricing plan

        New in *version 0.7*

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServicePricingPlanGetLegacy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_solver_pricing_plan(
            solver_key="solver_key",
            version="version",
        )
        """
        _response = self._raw_client.get_solver_pricing_plan(solver_key, version, request_options=request_options)
        return _response.data

    def list_jobs(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Job]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /{solver_key}/releases/{version}/jobs/page` instead.



        List of jobs in a specific released solver (limited to 20 jobs)

        New in *version 0.5*

        Removed in *version 0.7*: This endpoint is deprecated and will be removed in a future version

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Job]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.list_jobs(
            solver_key="solver_key",
            version="version",
        )
        """
        _response = self._raw_client.list_jobs(solver_key, version, request_options=request_options)
        return _response.data

    def create_solver_job(
        self,
        solver_key: str,
        version: str,
        *,
        values: KeywordArguments,
        hidden: typing.Optional[bool] = None,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        Creates a job in a specific release with given inputs. This operation does not start the job.

        New in *version 0.5*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.create_solver_job(
            solver_key="solver_key",
            version="version",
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
        _response = self._raw_client.create_solver_job(
            solver_key,
            version,
            values=values,
            hidden=hidden,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request_options=request_options,
        )
        return _response.data

    def get_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Job:
        """
        Gets job of a given solver

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_job(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def delete_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing solver job

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.delete_job(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.delete_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def delete_job_assets(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes assets associated with an existing solver job. N.B. this renders the solver job un-startable

        New in *version 0.12*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.delete_job_assets(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.delete_job_assets(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def start_job(
        self,
        solver_key: str,
        version: str,
        job_id: str,
        *,
        cluster_id: typing.Optional[ClusterId] = None,
        request: typing.Optional[JobEncryptionInputs] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobStatus:
        """
        Starts job job_id created with the solver solver_key:version

        Added in *version 0.4.3*: query parameter `cluster_id`

        Added in *version 0.6*: responds with a 202 when successfully starting a computation

        Changed in *version 0.7*: query parameter `cluster_id` deprecated

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        cluster_id : typing.Optional[ClusterId]

        request : typing.Optional[JobEncryptionInputs]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Job already started

        Examples
        --------
        from fern import FernApi, JobEncryptionInputs

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.start_job(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
            request=JobEncryptionInputs(
                root_key="MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY=",
                input_port_to_file_id={"input_file": "input_file"},
            ),
        )
        """
        _response = self._raw_client.start_job(
            solver_key, version, job_id, cluster_id=cluster_id, request=request, request_options=request_options
        )
        return _response.data

    def stop_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Stops a running job

        New in *version 0.5*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.stop_job(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.stop_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def inspect_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Inspects the current status of a job

        New in *version 0.5*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.inspect_job(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.inspect_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def get_job_custom_metadata(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobMetadata:
        """
        Gets custom metadata from a job

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.get_job_custom_metadata(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_job_custom_metadata(
            solver_key, version, job_id, request_options=request_options
        )
        return _response.data

    def replace_job_custom_metadata(
        self,
        solver_key: str,
        version: str,
        job_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, MetaValueType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMetadata:
        """
        Updates custom metadata from a job

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.replace_job_custom_metadata(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
            metadata={
                "bool": "true",
                "float": "3.14",
                "int": "42",
                "str": "hej med dig",
            },
        )
        """
        _response = self._raw_client.replace_job_custom_metadata(
            solver_key, version, job_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    def list_all_solvers_jobs_v0solvers_releases_jobs_get(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        metadata_any: typing.Optional[typing.Sequence[str]] = None,
        metadata_all: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageJob:
        """
        List of all jobs created for any released solver (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        metadata_any : typing.Optional[typing.Sequence[str]]

            Filters jobs based on **any** of the matches on custom metadata fields.

            *Format*: `key:pattern` where pattern can contain glob wildcards

        metadata_all : typing.Optional[typing.Sequence[str]]

            Filters jobs based on **all** of the matches on custom metadata fields.

            *Format*: `key:pattern` where pattern can contain glob wildcards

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
        client.solvers.list_all_solvers_jobs_v0solvers_releases_jobs_get()
        """
        _response = self._raw_client.list_all_solvers_jobs_v0solvers_releases_jobs_get(
            limit=limit,
            offset=offset,
            metadata_any=metadata_any,
            metadata_all=metadata_all,
            request_options=request_options,
        )
        return _response.data

    def batch_get_jobs_custom_metadata_v0solvers_releases_jobs_metadata_batch_get_get(
        self,
        *,
        job_ids: typing.Optional[typing.Union[JobId, typing.Sequence[JobId]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchGetJobMetadataResponse:
        """
        Gets custom metadata for multiple jobs in a single request

        New in *version 0.7*

        Parameters
        ----------
        job_ids : typing.Optional[typing.Union[JobId, typing.Sequence[JobId]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchGetJobMetadataResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.batch_get_jobs_custom_metadata_v0solvers_releases_jobs_metadata_batch_get_get(
            job_ids=["job_ids"],
        )
        """
        _response = self._raw_client.batch_get_jobs_custom_metadata_v0solvers_releases_jobs_metadata_batch_get_get(
            job_ids=job_ids, request_options=request_options
        )
        return _response.data

    def get_jobs_page(
        self,
        solver_key: str,
        version: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageJob:
        """
        List of jobs on a specific released solver (includes pagination)

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.get_jobs_page(
            solver_key="solver_key",
            version="version",
        )
        """
        _response = self._raw_client.get_jobs_page(
            solver_key, version, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def get_job_outputs(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobOutputs:
        """
        Parameters
        ----------
        solver_key : str

        version : str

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
        client.solvers.get_job_outputs(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_job_outputs(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def get_job_output_logfile(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Special extra output with persistent logs file for the solver run.

        **NOTE**: this is not a log stream but a predefined output that is only
        available after the job is done

        New in *version 0.4*

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Returns a log file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_job_output_logfile(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        with self._raw_client.get_job_output_logfile(solver_key, version, job_id, request_options=request_options) as r:
            yield from r.data

    def get_job_wallet(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletGetWithAvailableCreditsLegacy:
        """
        Get job wallet

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletGetWithAvailableCreditsLegacy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_job_wallet(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_job_wallet(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def get_job_pricing_unit(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PricingUnitGetLegacy:
        """
        Get job pricing unit

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PricingUnitGetLegacy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_job_pricing_unit(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_job_pricing_unit(solver_key, version, job_id, request_options=request_options)
        return _response.data

    def get_log_stream(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Returns a JobLog or an ErrorGet

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.solvers.get_log_stream(
            solver_key="solver_key",
            version="version",
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_log_stream(solver_key, version, job_id, request_options=request_options)
        return _response.data


class AsyncSolversClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSolversClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSolversClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSolversClient
        """
        return self._raw_client

    async def list_solvers(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Solver]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /v0/solvers/page` instead.



        Lists all available solvers (latest version)

        New in *version 0.5*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Solver]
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
            await client.solvers.list_solvers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_solvers(request_options=request_options)
        return _response.data

    async def list_all_solvers_paginated(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        solver_id: typing.Optional[str] = None,
        version_display: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageSolver:
        """
        Lists all available solvers (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        solver_id : typing.Optional[str]
            Filter by solver ID pattern

        version_display : typing.Optional[str]
            Filter by version display pattern

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageSolver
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
            await client.solvers.list_all_solvers_paginated()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_solvers_paginated(
            limit=limit,
            offset=offset,
            solver_id=solver_id,
            version_display=version_display,
            request_options=request_options,
        )
        return _response.data

    async def list_solvers_releases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Solver]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /v0/solvers/{solver_key}/releases/page` instead.



        Lists **all** released solvers (not just latest version)

        New in *version 0.5*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Solver]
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
            await client.solvers.list_solvers_releases()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_solvers_releases(request_options=request_options)
        return _response.data

    async def get_solver(self, solver_key: str, *, request_options: typing.Optional[RequestOptions] = None) -> Solver:
        """
        Gets latest release of a solver

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Solver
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
            await client.solvers.get_solver(
                solver_key="solver_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_solver(solver_key, request_options=request_options)
        return _response.data

    async def list_solver_releases(
        self, solver_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Solver]:
        """
        Lists all releases of a given (one) solver

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Solver]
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
            await client.solvers.list_solver_releases(
                solver_key="solver_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_solver_releases(solver_key, request_options=request_options)
        return _response.data

    async def list_solver_releases_paginated(
        self,
        solver_key: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageSolver:
        """
        Lists all releases of a give solver (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        solver_key : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageSolver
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
            await client.solvers.list_solver_releases_paginated(
                solver_key="solver_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_solver_releases_paginated(
            solver_key, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def get_solver_release(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Solver:
        """
        Gets a specific release of a solver

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Solver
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
            await client.solvers.get_solver_release(
                solver_key="solver_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_solver_release(solver_key, version, request_options=request_options)
        return _response.data

    async def list_solver_ports(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnePageSolverPort:
        """
        Lists inputs and outputs of a given solver

        New in *version 0.5*

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnePageSolverPort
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
            await client.solvers.list_solver_ports(
                solver_key="solver_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_solver_ports(solver_key, version, request_options=request_options)
        return _response.data

    async def get_solver_pricing_plan(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServicePricingPlanGetLegacy:
        """
        Gets solver pricing plan

        New in *version 0.7*

        Added in *version 0.7.1*: `version_display` field in the response

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServicePricingPlanGetLegacy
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
            await client.solvers.get_solver_pricing_plan(
                solver_key="solver_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_solver_pricing_plan(solver_key, version, request_options=request_options)
        return _response.data

    async def list_jobs(
        self, solver_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Job]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /{solver_key}/releases/{version}/jobs/page` instead.



        List of jobs in a specific released solver (limited to 20 jobs)

        New in *version 0.5*

        Removed in *version 0.7*: This endpoint is deprecated and will be removed in a future version

        Parameters
        ----------
        solver_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Job]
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
            await client.solvers.list_jobs(
                solver_key="solver_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_jobs(solver_key, version, request_options=request_options)
        return _response.data

    async def create_solver_job(
        self,
        solver_key: str,
        version: str,
        *,
        values: KeywordArguments,
        hidden: typing.Optional[bool] = None,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        Creates a job in a specific release with given inputs. This operation does not start the job.

        New in *version 0.5*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.create_solver_job(
                solver_key="solver_key",
                version="version",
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
        _response = await self._raw_client.create_solver_job(
            solver_key,
            version,
            values=values,
            hidden=hidden,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request_options=request_options,
        )
        return _response.data

    async def get_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Job:
        """
        Gets job of a given solver

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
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
            await client.solvers.get_job(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    async def delete_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing solver job

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.delete_job(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    async def delete_job_assets(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes assets associated with an existing solver job. N.B. this renders the solver job un-startable

        New in *version 0.12*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.delete_job_assets(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_job_assets(
            solver_key, version, job_id, request_options=request_options
        )
        return _response.data

    async def start_job(
        self,
        solver_key: str,
        version: str,
        job_id: str,
        *,
        cluster_id: typing.Optional[ClusterId] = None,
        request: typing.Optional[JobEncryptionInputs] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobStatus:
        """
        Starts job job_id created with the solver solver_key:version

        Added in *version 0.4.3*: query parameter `cluster_id`

        Added in *version 0.6*: responds with a 202 when successfully starting a computation

        Changed in *version 0.7*: query parameter `cluster_id` deprecated

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        cluster_id : typing.Optional[ClusterId]

        request : typing.Optional[JobEncryptionInputs]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatus
            Job already started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, JobEncryptionInputs

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.solvers.start_job(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
                request=JobEncryptionInputs(
                    root_key="MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY=",
                    input_port_to_file_id={"input_file": "input_file"},
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_job(
            solver_key, version, job_id, cluster_id=cluster_id, request=request, request_options=request_options
        )
        return _response.data

    async def stop_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Stops a running job

        New in *version 0.5*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.stop_job(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    async def inspect_job(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatus:
        """
        Inspects the current status of a job

        New in *version 0.5*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.inspect_job(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.inspect_job(solver_key, version, job_id, request_options=request_options)
        return _response.data

    async def get_job_custom_metadata(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobMetadata:
        """
        Gets custom metadata from a job

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.get_job_custom_metadata(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_custom_metadata(
            solver_key, version, job_id, request_options=request_options
        )
        return _response.data

    async def replace_job_custom_metadata(
        self,
        solver_key: str,
        version: str,
        job_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, MetaValueType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMetadata:
        """
        Updates custom metadata from a job

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.replace_job_custom_metadata(
                solver_key="solver_key",
                version="version",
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
        _response = await self._raw_client.replace_job_custom_metadata(
            solver_key, version, job_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def list_all_solvers_jobs_v0solvers_releases_jobs_get(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        metadata_any: typing.Optional[typing.Sequence[str]] = None,
        metadata_all: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageJob:
        """
        List of all jobs created for any released solver (paginated)

        New in *version 0.10-rc1*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        metadata_any : typing.Optional[typing.Sequence[str]]

            Filters jobs based on **any** of the matches on custom metadata fields.

            *Format*: `key:pattern` where pattern can contain glob wildcards

        metadata_all : typing.Optional[typing.Sequence[str]]

            Filters jobs based on **all** of the matches on custom metadata fields.

            *Format*: `key:pattern` where pattern can contain glob wildcards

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
            await client.solvers.list_all_solvers_jobs_v0solvers_releases_jobs_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_solvers_jobs_v0solvers_releases_jobs_get(
            limit=limit,
            offset=offset,
            metadata_any=metadata_any,
            metadata_all=metadata_all,
            request_options=request_options,
        )
        return _response.data

    async def batch_get_jobs_custom_metadata_v0solvers_releases_jobs_metadata_batch_get_get(
        self,
        *,
        job_ids: typing.Optional[typing.Union[JobId, typing.Sequence[JobId]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchGetJobMetadataResponse:
        """
        Gets custom metadata for multiple jobs in a single request

        New in *version 0.7*

        Parameters
        ----------
        job_ids : typing.Optional[typing.Union[JobId, typing.Sequence[JobId]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchGetJobMetadataResponse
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
            await client.solvers.batch_get_jobs_custom_metadata_v0solvers_releases_jobs_metadata_batch_get_get(
                job_ids=["job_ids"],
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.batch_get_jobs_custom_metadata_v0solvers_releases_jobs_metadata_batch_get_get(
                job_ids=job_ids, request_options=request_options
            )
        )
        return _response.data

    async def get_jobs_page(
        self,
        solver_key: str,
        version: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageJob:
        """
        List of jobs on a specific released solver (includes pagination)

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.get_jobs_page(
                solver_key="solver_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_jobs_page(
            solver_key, version, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def get_job_outputs(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobOutputs:
        """
        Parameters
        ----------
        solver_key : str

        version : str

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
            await client.solvers.get_job_outputs(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_outputs(solver_key, version, job_id, request_options=request_options)
        return _response.data

    async def get_job_output_logfile(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Special extra output with persistent logs file for the solver run.

        **NOTE**: this is not a log stream but a predefined output that is only
        available after the job is done

        New in *version 0.4*

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Returns a log file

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
            await client.solvers.get_job_output_logfile(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_job_output_logfile(
            solver_key, version, job_id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_job_wallet(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletGetWithAvailableCreditsLegacy:
        """
        Get job wallet

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletGetWithAvailableCreditsLegacy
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
            await client.solvers.get_job_wallet(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_wallet(solver_key, version, job_id, request_options=request_options)
        return _response.data

    async def get_job_pricing_unit(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PricingUnitGetLegacy:
        """
        Get job pricing unit

        New in *version 0.7*

        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PricingUnitGetLegacy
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
            await client.solvers.get_job_pricing_unit(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_pricing_unit(
            solver_key, version, job_id, request_options=request_options
        )
        return _response.data

    async def get_log_stream(
        self, solver_key: str, version: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        solver_key : str

        version : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Returns a JobLog or an ErrorGet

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
            await client.solvers.get_log_stream(
                solver_key="solver_key",
                version="version",
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_stream(solver_key, version, job_id, request_options=request_options)
        return _response.data
