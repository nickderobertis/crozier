

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.blueprint_installation_job import BlueprintInstallationJob
from ..types.blueprint_job import BlueprintJob
from ..types.blueprint_job_id import BlueprintJobId
from ..types.job import Job
from ..types.job_id import JobId
from .types.list_blueprint_jobs_response import ListBlueprintJobsResponse
from .types.retry_installation_job_response import RetryInstallationJobResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_job(self, job_id: JobId, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Job]:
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
        HttpResponse[Job]
            Current status of the blueprint
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Job,
                    parse_obj_as(
                        type_=Job,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_blueprint_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListBlueprintJobsResponse]:
        """
        List all blueprint jobs

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListBlueprintJobsResponse]
            Blueprint jobs
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/jobs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListBlueprintJobsResponse,
                    parse_obj_as(
                        type_=ListBlueprintJobsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BlueprintJob]:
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
        HttpResponse[BlueprintJob]
            Job status
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintJob,
                    parse_obj_as(
                        type_=BlueprintJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def continue_installation_job(
        self,
        job_id: BlueprintJobId,
        *,
        source_auth_token: typing.Optional[str] = OMIT,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        sync_notes: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BlueprintInstallationJob]:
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
        HttpResponse[BlueprintInstallationJob]
            Blueprint installation job continued
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}:continue",
            method="POST",
            json={
                "source_auth_token": source_auth_token,
                "resources_to_ignore": resources_to_ignore,
                "sync_notes": sync_notes,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintInstallationJob,
                    parse_obj_as(
                        type_=BlueprintInstallationJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def retry_installation_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RetryInstallationJobResponse]:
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
        HttpResponse[RetryInstallationJobResponse]
            Retry install job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}:retry",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RetryInstallationJobResponse,
                    parse_obj_as(
                        type_=RetryInstallationJobResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BlueprintJob]:
        """
        Cancel a blueprint job if it is still running.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintJob]
            Blueprint job cancelled
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}:cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintJob,
                    parse_obj_as(
                        type_=BlueprintJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_job(
        self, job_id: JobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Job]:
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
        AsyncHttpResponse[Job]
            Current status of the blueprint
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Job,
                    parse_obj_as(
                        type_=Job,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_blueprint_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListBlueprintJobsResponse]:
        """
        List all blueprint jobs

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListBlueprintJobsResponse]
            Blueprint jobs
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/jobs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListBlueprintJobsResponse,
                    parse_obj_as(
                        type_=ListBlueprintJobsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BlueprintJob]:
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
        AsyncHttpResponse[BlueprintJob]
            Job status
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintJob,
                    parse_obj_as(
                        type_=BlueprintJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def continue_installation_job(
        self,
        job_id: BlueprintJobId,
        *,
        source_auth_token: typing.Optional[str] = OMIT,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        sync_notes: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BlueprintInstallationJob]:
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
        AsyncHttpResponse[BlueprintInstallationJob]
            Blueprint installation job continued
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}:continue",
            method="POST",
            json={
                "source_auth_token": source_auth_token,
                "resources_to_ignore": resources_to_ignore,
                "sync_notes": sync_notes,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintInstallationJob,
                    parse_obj_as(
                        type_=BlueprintInstallationJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def retry_installation_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RetryInstallationJobResponse]:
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
        AsyncHttpResponse[RetryInstallationJobResponse]
            Retry install job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}:retry",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RetryInstallationJobResponse,
                    parse_obj_as(
                        type_=RetryInstallationJobResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_blueprint_job(
        self, job_id: BlueprintJobId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BlueprintJob]:
        """
        Cancel a blueprint job if it is still running.

        Parameters
        ----------
        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintJob]
            Blueprint job cancelled
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/jobs/{encode_path_param(job_id)}:cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintJob,
                    parse_obj_as(
                        type_=BlueprintJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
