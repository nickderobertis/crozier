

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.blueprint_installation_job import BlueprintInstallationJob
from ..types.blueprint_job import BlueprintJob
from ..types.blueprint_job_id import BlueprintJobId
from ..types.job import Job
from ..types.job_id import JobId
from .raw_client import AsyncRawJobsClient, RawJobsClient
from .types.list_blueprint_jobs_response import ListBlueprintJobsResponse
from .types.retry_installation_job_response import RetryInstallationJobResponse


OMIT = typing.cast(typing.Any, ...)


class JobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJobsClient
        """
        return self._raw_client

    def get_job(self, job_id: JobId, *, request_options: typing.Optional[RequestOptions] = None) -> Job:
        """
        Get the current status of a blueprint (export or import)

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Current status of the blueprint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.get_job(
            job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
        )
        """
        _response = self._raw_client.get_job(job_id, request_options=request_options)
        return _response.data

    def list_blueprint_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListBlueprintJobsResponse:
        """
        List all blueprint jobs

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListBlueprintJobsResponse
            Blueprint jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.list_blueprint_jobs()
        """
        _response = self._raw_client.list_blueprint_jobs(request_options=request_options)
        return _response.data

    def get_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintJob:
        """
        Poll the current state of a job. Serves both Terraform (v2) and V3-engine jobs —
        check `sync_engine` (`terraform` | `v3`) to tell them apart. V3 jobs additionally
        expose live `resource_progress[]`. V3 single-install and bulk-install child jobs
        are polled here.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintJob
            Job status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.get_blueprint_job(
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.get_blueprint_job(job_id, request_options=request_options)
        return _response.data

    def continue_installation_job(
        self,
        job_id: BlueprintJobId,
        *,
        source_auth_token: typing.Optional[str] = OMIT,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        sync_notes: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintInstallationJob:
        """
        Resume an installation job that is paused at `status: "WAITING_USER_ACTION"` after
        planning. Works for both Terraform and V3 jobs. Not needed for V3 installs created
        with `auto_apply: true` (including all bulk-install child jobs), which apply
        without pausing.

        Also resumes a V3 install paused at `status: "REAUTH_REQUIRED"`, where the
        caller's credentials could not safely cover another run. The job keeps its
        `job_id`, so resuming continues from the operation-log checkpoint rather than
        re-applying completed work. The request's bearer token becomes the destination
        credential; for a cross-org install whose SOURCE credential also expired, send a
        freshly scoped source token as `source_auth_token` — the destination bearer is not
        a valid substitute for it.

        Parameters
        ----------
        job_id : BlueprintJobId

        source_auth_token : typing.Optional[str]
            A freshly issued bearer for the SOURCE organization, used only when resuming a
            job paused at `REAUTH_REQUIRED` whose source credential also expired. Applies to
            cross-org installs: apply-time reads such as the authenticated File API fallback
            for private source files run against the source org, so the destination bearer
            cannot stand in for them. Omit it to keep the source token the job already has.

        resources_to_ignore : typing.Optional[typing.Sequence[str]]
            List of resource addresses to ignore changes for. When a resource is marked as create, it will be ignored and not created.

        sync_notes : typing.Optional[bool]
            When `true`, the source blueprint's `notes` overwrite the destination
            blueprint's `notes`. Defaults to `false`, which leaves the
            destination's notes untouched.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintInstallationJob
            Blueprint installation job continued

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.continue_installation_job(
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.continue_installation_job(
            job_id,
            source_auth_token=source_auth_token,
            resources_to_ignore=resources_to_ignore,
            sync_notes=sync_notes,
            request_options=request_options,
        )
        return _response.data

    def retry_installation_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RetryInstallationJobResponse:
        """
        Retry a finished V3 installation job whose status is `FAILED` or
        `PARTIAL_SUCCESS`. Starts a fresh install job (new `job_id`) with the same
        source/destination and `auto_apply: true` — no `:continue` call is needed.
        The plan phase re-resolves every resource: already-synced resources no-op,
        so effectively only the failed resources are re-applied.

        Must be called by a user of the destination org (where the job lives); the
        caller's bearer token is used as the destination token. The plan reuses the
        manifest persisted by the original install, so no source-org access is
        required. The original job's `options` (ignored resources, sync_notes) are
        reused when present; older jobs without persisted options fall back to the
        destination blueprint's `ignored_resource_addresses`.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RetryInstallationJobResponse
            Retry install job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.retry_installation_job(
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.retry_installation_job(job_id, request_options=request_options)
        return _response.data

    def cancel_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintJob:
        """
        Cancel a blueprint job if it is still running.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintJob
            Blueprint job cancelled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.cancel_blueprint_job(
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.cancel_blueprint_job(job_id, request_options=request_options)
        return _response.data


class AsyncJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJobsClient
        """
        return self._raw_client

    async def get_job(self, job_id: JobId, *, request_options: typing.Optional[RequestOptions] = None) -> Job:
        """
        Get the current status of a blueprint (export or import)

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Current status of the blueprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.get_job(
                job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job(job_id, request_options=request_options)
        return _response.data

    async def list_blueprint_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListBlueprintJobsResponse:
        """
        List all blueprint jobs

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListBlueprintJobsResponse
            Blueprint jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.list_blueprint_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_blueprint_jobs(request_options=request_options)
        return _response.data

    async def get_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintJob:
        """
        Poll the current state of a job. Serves both Terraform (v2) and V3-engine jobs —
        check `sync_engine` (`terraform` | `v3`) to tell them apart. V3 jobs additionally
        expose live `resource_progress[]`. V3 single-install and bulk-install child jobs
        are polled here.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintJob
            Job status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.get_blueprint_job(
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_blueprint_job(job_id, request_options=request_options)
        return _response.data

    async def continue_installation_job(
        self,
        job_id: BlueprintJobId,
        *,
        source_auth_token: typing.Optional[str] = OMIT,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        sync_notes: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintInstallationJob:
        """
        Resume an installation job that is paused at `status: "WAITING_USER_ACTION"` after
        planning. Works for both Terraform and V3 jobs. Not needed for V3 installs created
        with `auto_apply: true` (including all bulk-install child jobs), which apply
        without pausing.

        Also resumes a V3 install paused at `status: "REAUTH_REQUIRED"`, where the
        caller's credentials could not safely cover another run. The job keeps its
        `job_id`, so resuming continues from the operation-log checkpoint rather than
        re-applying completed work. The request's bearer token becomes the destination
        credential; for a cross-org install whose SOURCE credential also expired, send a
        freshly scoped source token as `source_auth_token` — the destination bearer is not
        a valid substitute for it.

        Parameters
        ----------
        job_id : BlueprintJobId

        source_auth_token : typing.Optional[str]
            A freshly issued bearer for the SOURCE organization, used only when resuming a
            job paused at `REAUTH_REQUIRED` whose source credential also expired. Applies to
            cross-org installs: apply-time reads such as the authenticated File API fallback
            for private source files run against the source org, so the destination bearer
            cannot stand in for them. Omit it to keep the source token the job already has.

        resources_to_ignore : typing.Optional[typing.Sequence[str]]
            List of resource addresses to ignore changes for. When a resource is marked as create, it will be ignored and not created.

        sync_notes : typing.Optional[bool]
            When `true`, the source blueprint's `notes` overwrite the destination
            blueprint's `notes`. Defaults to `false`, which leaves the
            destination's notes untouched.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintInstallationJob
            Blueprint installation job continued

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.continue_installation_job(
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.continue_installation_job(
            job_id,
            source_auth_token=source_auth_token,
            resources_to_ignore=resources_to_ignore,
            sync_notes=sync_notes,
            request_options=request_options,
        )
        return _response.data

    async def retry_installation_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RetryInstallationJobResponse:
        """
        Retry a finished V3 installation job whose status is `FAILED` or
        `PARTIAL_SUCCESS`. Starts a fresh install job (new `job_id`) with the same
        source/destination and `auto_apply: true` — no `:continue` call is needed.
        The plan phase re-resolves every resource: already-synced resources no-op,
        so effectively only the failed resources are re-applied.

        Must be called by a user of the destination org (where the job lives); the
        caller's bearer token is used as the destination token. The plan reuses the
        manifest persisted by the original install, so no source-org access is
        required. The original job's `options` (ignored resources, sync_notes) are
        reused when present; older jobs without persisted options fall back to the
        destination blueprint's `ignored_resource_addresses`.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RetryInstallationJobResponse
            Retry install job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.retry_installation_job(
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_installation_job(job_id, request_options=request_options)
        return _response.data

    async def cancel_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintJob:
        """
        Cancel a blueprint job if it is still running.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintJob
            Blueprint job cancelled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.cancel_blueprint_job(
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_blueprint_job(job_id, request_options=request_options)
        return _response.data
