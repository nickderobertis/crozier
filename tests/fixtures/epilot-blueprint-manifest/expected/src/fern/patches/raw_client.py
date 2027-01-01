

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
from ..errors.not_found_error import NotFoundError
from ..types.blueprint_id import BlueprintId
from ..types.blueprint_patch import BlueprintPatch
from ..types.blueprint_patch_with_results import BlueprintPatchWithResults
from ..types.detect_changes_result import DetectChangesResult
from ..types.org_patch_execution import OrgPatchExecution
from ..types.patch_resource_diff import PatchResourceDiff
from .types.list_patches_response import ListPatchesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPatchesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def detect_patch_changes(
        self,
        blueprint_id: BlueprintId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        dest_org_id: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        rollout_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DetectChangesResult]:
        """
        Detect changes between the current state of a blueprint's resources and its tfstate baseline.
        Returns field-level diffs for resources that have been modified since the blueprint was last installed/exported.

        Parameters
        ----------
        blueprint_id : BlueprintId

        source_org_id : typing.Optional[str]
            Organization ID of the source org where changes were made

        dest_org_id : typing.Optional[str]
            Organization ID of a destination org (used to load tfstate baseline)

        dest_blueprint_id : typing.Optional[str]
            Blueprint ID in the destination org (used to locate tfstate in S3)

        rollout_id : typing.Optional[str]
            ID of the mass rollout

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DetectChangesResult]
            Detected changes
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches:detect",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "dest_org_id": dest_org_id,
                "dest_blueprint_id": dest_blueprint_id,
                "rollout_id": rollout_id,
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
                    DetectChangesResult,
                    parse_obj_as(
                        type_=DetectChangesResult,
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

    def list_patches(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListPatchesResponse]:
        """
        List all patches for a blueprint.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListPatchesResponse]
            List of patches
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListPatchesResponse,
                    parse_obj_as(
                        type_=ListPatchesResponse,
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

    def create_patch(
        self,
        blueprint_id_path_param: BlueprintId,
        *,
        blueprint_id: BlueprintId,
        rollout_id: str,
        source_org_id: str,
        name: str,
        resources: typing.Sequence[PatchResourceDiff],
        description: typing.Optional[str] = OMIT,
        changelog: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BlueprintPatch]:
        """
        Create a new patch for a blueprint.

        Parameters
        ----------
        blueprint_id_path_param : BlueprintId

        blueprint_id : BlueprintId

        rollout_id : str

        source_org_id : str

        name : str

        resources : typing.Sequence[PatchResourceDiff]

        description : typing.Optional[str]

        changelog : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintPatch]
            Patch created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id_path_param)}/patches",
            method="POST",
            json={
                "blueprint_id": blueprint_id,
                "rollout_id": rollout_id,
                "source_org_id": source_org_id,
                "name": name,
                "description": description,
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[PatchResourceDiff], direction="write"
                ),
                "changelog": changelog,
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
                    BlueprintPatch,
                    parse_obj_as(
                        type_=BlueprintPatch,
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

    def get_patch(
        self, blueprint_id: BlueprintId, patch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BlueprintPatchWithResults]:
        """
        Get a patch by ID, including per-org execution results.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintPatchWithResults]
            Patch details
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches/{encode_path_param(patch_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintPatchWithResults,
                    parse_obj_as(
                        type_=BlueprintPatchWithResults,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def apply_patch(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        *,
        org_id: str,
        org_name: str,
        dest_blueprint_id: str,
        dest_org_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrgPatchExecution]:
        """
        Apply a patch to a single destination org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : str

        dest_blueprint_id : str

        dest_org_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org (e.g. pipeline token)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrgPatchExecution]
            Patch execution result
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches/{encode_path_param(patch_id)}:apply",
            method="POST",
            json={
                "org_id": org_id,
                "org_name": org_name,
                "dest_blueprint_id": dest_blueprint_id,
                "dest_org_id": dest_org_id,
                "destination_auth_token": destination_auth_token,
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
                    OrgPatchExecution,
                    parse_obj_as(
                        type_=OrgPatchExecution,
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

    def retry_patch_org(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        org_id: str,
        *,
        org_name: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrgPatchExecution]:
        """
        Retry a failed patch execution for a specific org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : typing.Optional[str]

        dest_blueprint_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrgPatchExecution]
            Retry execution result
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches/{encode_path_param(patch_id)}/orgs/{encode_path_param(org_id)}:retry",
            method="POST",
            json={
                "org_name": org_name,
                "dest_blueprint_id": dest_blueprint_id,
                "destination_auth_token": destination_auth_token,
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
                    OrgPatchExecution,
                    parse_obj_as(
                        type_=OrgPatchExecution,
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


class AsyncRawPatchesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def detect_patch_changes(
        self,
        blueprint_id: BlueprintId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        dest_org_id: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        rollout_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DetectChangesResult]:
        """
        Detect changes between the current state of a blueprint's resources and its tfstate baseline.
        Returns field-level diffs for resources that have been modified since the blueprint was last installed/exported.

        Parameters
        ----------
        blueprint_id : BlueprintId

        source_org_id : typing.Optional[str]
            Organization ID of the source org where changes were made

        dest_org_id : typing.Optional[str]
            Organization ID of a destination org (used to load tfstate baseline)

        dest_blueprint_id : typing.Optional[str]
            Blueprint ID in the destination org (used to locate tfstate in S3)

        rollout_id : typing.Optional[str]
            ID of the mass rollout

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DetectChangesResult]
            Detected changes
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches:detect",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "dest_org_id": dest_org_id,
                "dest_blueprint_id": dest_blueprint_id,
                "rollout_id": rollout_id,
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
                    DetectChangesResult,
                    parse_obj_as(
                        type_=DetectChangesResult,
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

    async def list_patches(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListPatchesResponse]:
        """
        List all patches for a blueprint.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListPatchesResponse]
            List of patches
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListPatchesResponse,
                    parse_obj_as(
                        type_=ListPatchesResponse,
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

    async def create_patch(
        self,
        blueprint_id_path_param: BlueprintId,
        *,
        blueprint_id: BlueprintId,
        rollout_id: str,
        source_org_id: str,
        name: str,
        resources: typing.Sequence[PatchResourceDiff],
        description: typing.Optional[str] = OMIT,
        changelog: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BlueprintPatch]:
        """
        Create a new patch for a blueprint.

        Parameters
        ----------
        blueprint_id_path_param : BlueprintId

        blueprint_id : BlueprintId

        rollout_id : str

        source_org_id : str

        name : str

        resources : typing.Sequence[PatchResourceDiff]

        description : typing.Optional[str]

        changelog : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintPatch]
            Patch created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id_path_param)}/patches",
            method="POST",
            json={
                "blueprint_id": blueprint_id,
                "rollout_id": rollout_id,
                "source_org_id": source_org_id,
                "name": name,
                "description": description,
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[PatchResourceDiff], direction="write"
                ),
                "changelog": changelog,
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
                    BlueprintPatch,
                    parse_obj_as(
                        type_=BlueprintPatch,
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

    async def get_patch(
        self, blueprint_id: BlueprintId, patch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BlueprintPatchWithResults]:
        """
        Get a patch by ID, including per-org execution results.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintPatchWithResults]
            Patch details
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches/{encode_path_param(patch_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintPatchWithResults,
                    parse_obj_as(
                        type_=BlueprintPatchWithResults,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def apply_patch(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        *,
        org_id: str,
        org_name: str,
        dest_blueprint_id: str,
        dest_org_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrgPatchExecution]:
        """
        Apply a patch to a single destination org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : str

        dest_blueprint_id : str

        dest_org_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org (e.g. pipeline token)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrgPatchExecution]
            Patch execution result
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches/{encode_path_param(patch_id)}:apply",
            method="POST",
            json={
                "org_id": org_id,
                "org_name": org_name,
                "dest_blueprint_id": dest_blueprint_id,
                "dest_org_id": dest_org_id,
                "destination_auth_token": destination_auth_token,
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
                    OrgPatchExecution,
                    parse_obj_as(
                        type_=OrgPatchExecution,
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

    async def retry_patch_org(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        org_id: str,
        *,
        org_name: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrgPatchExecution]:
        """
        Retry a failed patch execution for a specific org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : typing.Optional[str]

        dest_blueprint_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrgPatchExecution]
            Retry execution result
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/patches/{encode_path_param(patch_id)}/orgs/{encode_path_param(org_id)}:retry",
            method="POST",
            json={
                "org_name": org_name,
                "dest_blueprint_id": dest_blueprint_id,
                "destination_auth_token": destination_auth_token,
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
                    OrgPatchExecution,
                    parse_obj_as(
                        type_=OrgPatchExecution,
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
