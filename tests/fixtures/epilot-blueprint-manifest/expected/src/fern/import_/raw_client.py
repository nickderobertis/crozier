

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.job_id import JobId
from ..types.resource_replacement import ResourceReplacement
from .types.apply_plan_response import ApplyPlanResponse
from .types.create_plan_request import CreatePlanRequest
from .types.create_plan_response import CreatePlanResponse
from .types.upload_manifest_response import UploadManifestResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawImportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def upload_manifest(
        self, *, filename: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UploadManifestResponse]:
        """
        Create pre-signed S3 URL to upload a manifest file.

        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadManifestResponse]
            Pre-signed URL for POST / PUT upload
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest:uploadManifest",
            method="POST",
            json={
                "filename": filename,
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
                    UploadManifestResponse,
                    parse_obj_as(
                        type_=UploadManifestResponse,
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

    def create_plan(
        self, *, request: CreatePlanRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreatePlanResponse]:
        """
        Creates a new import job from an uploaded manifest file and returns the plan.

        Creates an updated plan for an installed manifest when `manifest_id` is passed

        Parameters
        ----------
        request : CreatePlanRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreatePlanResponse]
            Created Import Job ID
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/jobs:createPlan",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreatePlanRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreatePlanResponse,
                    parse_obj_as(
                        type_=CreatePlanResponse,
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

    def apply_plan(
        self,
        job_id: JobId,
        *,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        resource_replacements: typing.Optional[typing.Sequence[ResourceReplacement]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplyPlanResponse]:
        """
        Apply a plan returned by `createPlan`.

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        resources_to_ignore : typing.Optional[typing.Sequence[str]]
            List of resources to ignore changes for

        resource_replacements : typing.Optional[typing.Sequence[ResourceReplacement]]
            List of resource replacements to apply during import

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplyPlanResponse]
            Applied Import Job ID
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/jobs/{encode_path_param(job_id)}:applyPlan",
            method="POST",
            json={
                "resourcesToIgnore": resources_to_ignore,
                "resourceReplacements": convert_and_respect_annotation_metadata(
                    object_=resource_replacements, annotation=typing.Sequence[ResourceReplacement], direction="write"
                ),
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
                    ApplyPlanResponse,
                    parse_obj_as(
                        type_=ApplyPlanResponse,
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


class AsyncRawImportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def upload_manifest(
        self, *, filename: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UploadManifestResponse]:
        """
        Create pre-signed S3 URL to upload a manifest file.

        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadManifestResponse]
            Pre-signed URL for POST / PUT upload
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest:uploadManifest",
            method="POST",
            json={
                "filename": filename,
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
                    UploadManifestResponse,
                    parse_obj_as(
                        type_=UploadManifestResponse,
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

    async def create_plan(
        self, *, request: CreatePlanRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreatePlanResponse]:
        """
        Creates a new import job from an uploaded manifest file and returns the plan.

        Creates an updated plan for an installed manifest when `manifest_id` is passed

        Parameters
        ----------
        request : CreatePlanRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreatePlanResponse]
            Created Import Job ID
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/jobs:createPlan",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreatePlanRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreatePlanResponse,
                    parse_obj_as(
                        type_=CreatePlanResponse,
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

    async def apply_plan(
        self,
        job_id: JobId,
        *,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        resource_replacements: typing.Optional[typing.Sequence[ResourceReplacement]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplyPlanResponse]:
        """
        Apply a plan returned by `createPlan`.

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        resources_to_ignore : typing.Optional[typing.Sequence[str]]
            List of resources to ignore changes for

        resource_replacements : typing.Optional[typing.Sequence[ResourceReplacement]]
            List of resource replacements to apply during import

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplyPlanResponse]
            Applied Import Job ID
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/jobs/{encode_path_param(job_id)}:applyPlan",
            method="POST",
            json={
                "resourcesToIgnore": resources_to_ignore,
                "resourceReplacements": convert_and_respect_annotation_metadata(
                    object_=resource_replacements, annotation=typing.Sequence[ResourceReplacement], direction="write"
                ),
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
                    ApplyPlanResponse,
                    parse_obj_as(
                        type_=ApplyPlanResponse,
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
