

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
from .types.create_export_request_resources_item import CreateExportRequestResourcesItem
from .types.create_export_response import CreateExportResponse
from .types.export_manifest_request_language import ExportManifestRequestLanguage
from .types.export_manifest_request_metadata import ExportManifestRequestMetadata
from .types.export_manifest_response import ExportManifestResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_export(
        self,
        *,
        resources: typing.Sequence[CreateExportRequestResourcesItem],
        job_id: typing.Optional[JobId] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        pipeline_id: typing.Optional[str] = OMIT,
        manifest_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateExportResponse]:
        """
        Creates a new Export Job with a list of available resources to export from the passed root resource.

        Multiple root resources can be added by calling this multiple times with the same jobId

        Parameters
        ----------
        resources : typing.Sequence[CreateExportRequestResourcesItem]

        job_id : typing.Optional[JobId]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        pipeline_id : typing.Optional[str]
            Pipeline ID selected when doing the sandbox sync

        manifest_id : typing.Optional[str]
            ID of the installed manifest to load the resource addresses from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateExportResponse]
            Created Export Job ID
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/jobs:createExport",
            method="POST",
            json={
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[CreateExportRequestResourcesItem], direction="write"
                ),
                "jobId": job_id,
                "isExportingMultipleResources": is_exporting_multiple_resources,
                "pipelineId": pipeline_id,
                "manifestId": manifest_id,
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
                    CreateExportResponse,
                    parse_obj_as(
                        type_=CreateExportResponse,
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

    def manifest(
        self,
        job_id: JobId,
        *,
        selected_resource_ids: typing.Sequence[str],
        resource_name: str,
        metadata: typing.Optional[ExportManifestRequestMetadata] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        generate_ai_summary: typing.Optional[bool] = OMIT,
        language: typing.Optional[ExportManifestRequestLanguage] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExportManifestResponse]:
        """
        Triggers exporting a manifest file using selected resoruce ids for a job created with `createExportJob`

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        selected_resource_ids : typing.Sequence[str]
            An array of resource IDs to export

        resource_name : str

        metadata : typing.Optional[ExportManifestRequestMetadata]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        generate_ai_summary : typing.Optional[bool]

        language : typing.Optional[ExportManifestRequestLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExportManifestResponse]
            Export Job ID
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/jobs/{encode_path_param(job_id)}:exportManifest",
            method="POST",
            json={
                "selectedResourceIds": selected_resource_ids,
                "resourceName": resource_name,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=ExportManifestRequestMetadata, direction="write"
                ),
                "isExportingMultipleResources": is_exporting_multiple_resources,
                "generateAISummary": generate_ai_summary,
                "language": language,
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
                    ExportManifestResponse,
                    parse_obj_as(
                        type_=ExportManifestResponse,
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


class AsyncRawExportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_export(
        self,
        *,
        resources: typing.Sequence[CreateExportRequestResourcesItem],
        job_id: typing.Optional[JobId] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        pipeline_id: typing.Optional[str] = OMIT,
        manifest_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateExportResponse]:
        """
        Creates a new Export Job with a list of available resources to export from the passed root resource.

        Multiple root resources can be added by calling this multiple times with the same jobId

        Parameters
        ----------
        resources : typing.Sequence[CreateExportRequestResourcesItem]

        job_id : typing.Optional[JobId]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        pipeline_id : typing.Optional[str]
            Pipeline ID selected when doing the sandbox sync

        manifest_id : typing.Optional[str]
            ID of the installed manifest to load the resource addresses from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateExportResponse]
            Created Export Job ID
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/jobs:createExport",
            method="POST",
            json={
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[CreateExportRequestResourcesItem], direction="write"
                ),
                "jobId": job_id,
                "isExportingMultipleResources": is_exporting_multiple_resources,
                "pipelineId": pipeline_id,
                "manifestId": manifest_id,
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
                    CreateExportResponse,
                    parse_obj_as(
                        type_=CreateExportResponse,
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

    async def manifest(
        self,
        job_id: JobId,
        *,
        selected_resource_ids: typing.Sequence[str],
        resource_name: str,
        metadata: typing.Optional[ExportManifestRequestMetadata] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        generate_ai_summary: typing.Optional[bool] = OMIT,
        language: typing.Optional[ExportManifestRequestLanguage] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExportManifestResponse]:
        """
        Triggers exporting a manifest file using selected resoruce ids for a job created with `createExportJob`

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        selected_resource_ids : typing.Sequence[str]
            An array of resource IDs to export

        resource_name : str

        metadata : typing.Optional[ExportManifestRequestMetadata]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        generate_ai_summary : typing.Optional[bool]

        language : typing.Optional[ExportManifestRequestLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExportManifestResponse]
            Export Job ID
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/jobs/{encode_path_param(job_id)}:exportManifest",
            method="POST",
            json={
                "selectedResourceIds": selected_resource_ids,
                "resourceName": resource_name,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=ExportManifestRequestMetadata, direction="write"
                ),
                "isExportingMultipleResources": is_exporting_multiple_resources,
                "generateAISummary": generate_ai_summary,
                "language": language,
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
                    ExportManifestResponse,
                    parse_obj_as(
                        type_=ExportManifestResponse,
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
