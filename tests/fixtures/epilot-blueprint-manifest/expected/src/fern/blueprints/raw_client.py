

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
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.not_found_error import NotFoundError
from ..types.blueprint import Blueprint
from ..types.blueprint_id import BlueprintId
from ..types.blueprint_installation_job_options import BlueprintInstallationJobOptions
from ..types.blueprint_job_id import BlueprintJobId
from ..types.blueprint_note import BlueprintNote
from ..types.blueprint_preview import BlueprintPreview
from ..types.blueprint_resource import BlueprintResource
from ..types.blueprint_resource_id import BlueprintResourceId
from ..types.blueprint_resource_impact_on_install_item import BlueprintResourceImpactOnInstallItem
from ..types.bulk_install import BulkInstall
from ..types.bulk_install_target import BulkInstallTarget
from ..types.bulk_install_target_input import BulkInstallTargetInput
from ..types.bulk_install_target_list import BulkInstallTargetList
from ..types.deployment_health_report import DeploymentHealthReport
from ..types.resource_node_type import ResourceNodeType
from ..types.restore_outcome import RestoreOutcome
from ..types.suggest_blueprint_resources_response import SuggestBlueprintResourcesResponse
from .types.add_blueprint_resource_response import AddBlueprintResourceResponse
from .types.bulk_add_blueprint_resources_response import BulkAddBlueprintResourcesResponse
from .types.bulk_delete_blueprint_resources_response import BulkDeleteBlueprintResourcesResponse
from .types.bulk_update_blueprint_resources_response import BulkUpdateBlueprintResourcesResponse
from .types.delete_blueprint_note_response import DeleteBlueprintNoteResponse
from .types.delete_blueprint_resource_response import DeleteBlueprintResourceResponse
from .types.export_blueprint_response import ExportBlueprintResponse
from .types.format_blueprint_description_response import FormatBlueprintDescriptionResponse
from .types.get_blueprint_lineage_v3response import GetBlueprintLineageV3Response
from .types.install_blueprint_request_mode import InstallBlueprintRequestMode
from .types.install_blueprint_request_source_blueprint_type import InstallBlueprintRequestSourceBlueprintType
from .types.install_blueprint_response import InstallBlueprintResponse
from .types.install_blueprint_v3request_session_credentials import InstallBlueprintV3RequestSessionCredentials
from .types.install_blueprint_v3request_source_blueprint_type import InstallBlueprintV3RequestSourceBlueprintType
from .types.install_blueprint_v3response import InstallBlueprintV3Response
from .types.list_blueprints_response import ListBlueprintsResponse
from .types.list_installed_marketplace_blueprints_response import ListInstalledMarketplaceBlueprintsResponse
from .types.list_marketplace_slugs_response import ListMarketplaceSlugsResponse
from .types.pre_install_blueprint_request_source_blueprint_type import PreInstallBlueprintRequestSourceBlueprintType
from .types.pre_install_blueprint_v3request_source_blueprint_type import PreInstallBlueprintV3RequestSourceBlueprintType
from .types.publish_blueprint_response import PublishBlueprintResponse
from .types.publish_blueprint_v3response import PublishBlueprintV3Response
from .types.restore_blueprint_deployment_v3response import RestoreBlueprintDeploymentV3Response
from .types.sync_dependencies_request_trigger import SyncDependenciesRequestTrigger
from .types.sync_dependencies_response import SyncDependenciesResponse
from .types.update_blueprint_resource_response import UpdateBlueprintResourceResponse
from .types.validate_blueprint_response import ValidateBlueprintResponse
from .types.verify_blueprint_request_sync_engine import VerifyBlueprintRequestSyncEngine
from .types.verify_blueprint_response import VerifyBlueprintResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBlueprintsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_blueprints(
        self, *, archived: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListBlueprintsResponse]:
        """
        List Custom and Installed Blueprints

        Parameters
        ----------
        archived : typing.Optional[bool]
            Filter blueprints by archived status. If true, returns only archived blueprints. If false or not provided, returns only non-archived blueprints.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListBlueprintsResponse]
            Blueprints
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints",
            method="GET",
            params={
                "archived": archived,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListBlueprintsResponse,
                    parse_obj_as(
                        type_=ListBlueprintsResponse,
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

    def create_blueprint(
        self, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Blueprint]:
        """
        Create a Blueprint

        Parameters
        ----------
        request : Blueprint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Blueprint]
            Created Blueprint
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Blueprint, direction="write"),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    def list_installed_marketplace_blueprints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListInstalledMarketplaceBlueprintsResponse]:
        """
        List installed Marketplace Blueprints for the organization.
        When multiple blueprints have the same slug, returns only the most recently created one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListInstalledMarketplaceBlueprintsResponse]
            Installed Marketplace Blueprints
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:marketplace",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListInstalledMarketplaceBlueprintsResponse,
                    parse_obj_as(
                        type_=ListInstalledMarketplaceBlueprintsResponse,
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

    def pre_install_blueprint(
        self,
        *,
        blueprint_file: typing.Optional[str] = OMIT,
        source_blueprint_type: typing.Optional[PreInstallBlueprintRequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BlueprintPreview]:
        """
        Pre-install a Blueprint based on a blueprint file. Format-agnostic: the engine is detected from the uploaded archive, so this endpoint accepts both Terraform exports and signed V3 packages. The returned preview's `sync_engine` says which install endpoint to call next. An archive that is neither a Terraform export nor a validly signed V3 package is rejected with 400.

        Parameters
        ----------
        blueprint_file : typing.Optional[str]
            URL to the blueprint zip file

        source_blueprint_type : typing.Optional[PreInstallBlueprintRequestSourceBlueprintType]

        slug : typing.Optional[str]
            Slug to enforce in this blueprint. Used in marketplace blueprints to keep it consistent with webflow.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintPreview]
            Blueprint preview data for UI display
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:pre-install",
            method="POST",
            json={
                "blueprint_file": blueprint_file,
                "source_blueprint_type": source_blueprint_type,
                "slug": slug,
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
                    BlueprintPreview,
                    parse_obj_as(
                        type_=BlueprintPreview,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_blueprint_preview(
        self, preview_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BlueprintPreview]:
        """
        Get Blueprint Preview by ID

        Parameters
        ----------
        preview_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintPreview]
            Blueprint Preview
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints:preview/{encode_path_param(preview_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintPreview,
                    parse_obj_as(
                        type_=BlueprintPreview,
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

    def install_blueprint(
        self,
        *,
        mode: InstallBlueprintRequestMode,
        source_org_id: typing.Optional[str] = OMIT,
        source_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        source_blueprint_file: typing.Optional[str] = OMIT,
        destination_org_id: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        source_auth_token: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        options: typing.Optional[BlueprintInstallationJobOptions] = OMIT,
        source_blueprint_type: typing.Optional[InstallBlueprintRequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        auto_enable_features: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InstallBlueprintResponse]:
        """
        Kick off a new blueprint installation job. Returns 202 Accepted with Location header pointing to the job resource

        Parameters
        ----------
        mode : InstallBlueprintRequestMode
            Installation mode

        source_org_id : typing.Optional[str]

        source_blueprint_id : typing.Optional[BlueprintId]

        source_blueprint_file : typing.Optional[str]
            URL to the blueprint zip file

        destination_org_id : typing.Optional[str]

        destination_blueprint_id : typing.Optional[BlueprintId]

        source_auth_token : typing.Optional[str]
            Auth token with access to the source org. Required for cross-org auto-verification when the caller's bearer token belongs to the destination org.

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org. Defaults to the caller's bearer token.

        options : typing.Optional[BlueprintInstallationJobOptions]

        source_blueprint_type : typing.Optional[InstallBlueprintRequestSourceBlueprintType]

        slug : typing.Optional[str]
            Slug to enforce in this blueprint. Used in marketplace blueprints to keep it consistent with webflow.

        auto_enable_features : typing.Optional[bool]
            If true, automatically enable required features in the destination org before installing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InstallBlueprintResponse]
            Blueprint installation job started
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprint:install",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "source_blueprint_file": source_blueprint_file,
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "source_auth_token": source_auth_token,
                "destination_auth_token": destination_auth_token,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=BlueprintInstallationJobOptions, direction="write"
                ),
                "mode": mode,
                "source_blueprint_type": source_blueprint_type,
                "slug": slug,
                "auto_enable_features": auto_enable_features,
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
                    InstallBlueprintResponse,
                    parse_obj_as(
                        type_=InstallBlueprintResponse,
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

    def get_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Blueprint]:
        """
        Get Blueprint by ID

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Blueprint]
            Blueprint
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    def update_blueprint(
        self, blueprint_id: BlueprintId, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Blueprint]:
        """
        Update a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : Blueprint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Blueprint]
            Updated Blueprint
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}",
            method="PUT",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Blueprint, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    def delete_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Blueprint]:
        """
        Delete a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Blueprint]
            Deleted Blueprint
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    def add_blueprint_note(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BlueprintNote]:
        """
        Append an internal note to a blueprint. `id`, `created_at` and `created_by`
        are stamped server-side from the caller, so notes cannot be backdated or
        attributed to someone else. Existing notes are never modified.

        Parameters
        ----------
        blueprint_id : BlueprintId

        text : str
            Plain-text note body. Must not be blank.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintNote]
            The created note
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/notes",
            method="POST",
            json={
                "text": text,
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
                    BlueprintNote,
                    parse_obj_as(
                        type_=BlueprintNote,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_blueprint_note(
        self, blueprint_id: BlueprintId, note_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteBlueprintNoteResponse]:
        """
        Remove a single internal note from a blueprint.

        Parameters
        ----------
        blueprint_id : BlueprintId

        note_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteBlueprintNoteResponse]
            The blueprint's remaining notes
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/notes/{encode_path_param(note_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteBlueprintNoteResponse,
                    parse_obj_as(
                        type_=DeleteBlueprintNoteResponse,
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

    def update_blueprint_note(
        self,
        blueprint_id: BlueprintId,
        note_id: str,
        *,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BlueprintNote]:
        """
        Rewrite the text of an existing internal note. The note keeps its position in
        the list along with `created_at` and `created_by`, so an edit cannot reassign
        authorship; `updated_at` is stamped server-side.

        Parameters
        ----------
        blueprint_id : BlueprintId

        note_id : str

        text : str
            Plain-text note body. Must not be blank.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintNote]
            The updated note
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/notes/{encode_path_param(note_id)}",
            method="PATCH",
            json={
                "text": text,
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
                    BlueprintNote,
                    parse_obj_as(
                        type_=BlueprintNote,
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

    def validate_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ValidateBlueprintResponse]:
        """
        Start a blueprint validation job. Validates Terraform for the blueprint (all types).
        Returns 202 Accepted with job_id. Poll GET /jobs/{job_id} for status, valid, and errors.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ValidateBlueprintResponse]
            Validation job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/validate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ValidateBlueprintResponse,
                    parse_obj_as(
                        type_=ValidateBlueprintResponse,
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

    def verify_blueprint(
        self,
        blueprint_id: BlueprintId,
        *,
        source_org_id: str,
        source_blueprint_id: BlueprintId,
        destination_org_id: str,
        destination_blueprint_id: BlueprintId,
        source_auth_token: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        installation_job_id: typing.Optional[BlueprintJobId] = OMIT,
        sync_engine: typing.Optional[VerifyBlueprintRequestSyncEngine] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VerifyBlueprintResponse]:
        """
        Start a blueprint verification job. Compares resource configurations between a source org
        and a destination org to verify that a sync/install was successful.
        Returns 202 Accepted with job_id. Poll GET /jobs/{job_id} for status, summary, and resource_results.

        Parameters
        ----------
        blueprint_id : BlueprintId

        source_org_id : str
            Organization ID of the source org

        source_blueprint_id : BlueprintId

        destination_org_id : str
            Organization ID of the destination org

        destination_blueprint_id : BlueprintId

        source_auth_token : typing.Optional[str]
            Auth token with access to the source org (e.g. pipeline token). If not provided, the caller's bearer token is used for both orgs.

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org. Required for cross-org verification when the caller token only has access to the source org. If not provided, the caller's bearer token is used for both orgs.

        installation_job_id : typing.Optional[BlueprintJobId]
            Optional install job this verification is checking. If omitted, the latest destination blueprint installation job is used when available.

        sync_engine : typing.Optional[VerifyBlueprintRequestSyncEngine]
            Optional install engine hint. Usually inferred from installation_job_id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerifyBlueprintResponse]
            Verification job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:verify",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "source_auth_token": source_auth_token,
                "destination_auth_token": destination_auth_token,
                "installation_job_id": installation_job_id,
                "sync_engine": sync_engine,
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
                    VerifyBlueprintResponse,
                    parse_obj_as(
                        type_=VerifyBlueprintResponse,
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

    def export_blueprint(
        self,
        blueprint_id: BlueprintId,
        *,
        destination_org_id: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[str] = OMIT,
        validate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExportBlueprintResponse]:
        """
        Kick off a new blueprint export job. Returns 202 Accepted with Location header pointing to the job resource.

        Parameters
        ----------
        blueprint_id : BlueprintId

        destination_org_id : typing.Optional[str]

        destination_blueprint_id : typing.Optional[str]

        validate : typing.Optional[bool]
            When true, run terraform validate before creating the export zip. If validation fails, the job will be marked as FAILED with errors.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExportBlueprintResponse]
            Blueprint export job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:export",
            method="POST",
            json={
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "validate": validate,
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
                    ExportBlueprintResponse,
                    parse_obj_as(
                        type_=ExportBlueprintResponse,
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

    def list_marketplace_slugs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListMarketplaceSlugsResponse]:
        """
        List all available marketplace blueprint slugs from Webflow CMS.
        Returns cached results when available.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListMarketplaceSlugsResponse]
            List of marketplace slugs
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/marketplace/slugs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMarketplaceSlugsResponse,
                    parse_obj_as(
                        type_=ListMarketplaceSlugsResponse,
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

    def publish_blueprint(
        self,
        *,
        blueprint_id: BlueprintId,
        slug: str,
        version: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PublishBlueprintResponse]:
        """
        Publish a blueprint to the marketplace. Exports the blueprint, uploads it to file-api with public access, and updates the Webflow CMS listing.

        Parameters
        ----------
        blueprint_id : BlueprintId

        slug : str
            The marketplace installation slug for the Webflow CMS item

        version : typing.Optional[str]
            The version string to set on the marketplace CMS item (e.g. "1.0.0")

        name : typing.Optional[str]
            The display name for the blueprint on the marketplace CMS item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublishBlueprintResponse]
            Blueprint publish job started
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:publish",
            method="POST",
            json={
                "blueprint_id": blueprint_id,
                "slug": slug,
                "version": version,
                "name": name,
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
                    PublishBlueprintResponse,
                    parse_obj_as(
                        type_=PublishBlueprintResponse,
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

    def format_blueprint_description(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FormatBlueprintDescriptionResponse]:
        """
        Format a blueprint description as markdown using AI.

        Parameters
        ----------
        blueprint_id : BlueprintId

        text : str
            Plain text to format as markdown

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FormatBlueprintDescriptionResponse]
            Successfully formatted description
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:format-description",
            method="POST",
            json={
                "text": text,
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
                    FormatBlueprintDescriptionResponse,
                    parse_obj_as(
                        type_=FormatBlueprintDescriptionResponse,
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

    def suggest_blueprint_resources(
        self,
        *,
        prompt: str,
        blueprint_id: typing.Optional[BlueprintId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SuggestBlueprintResourcesResponse]:
        """
        Suggest resources to add to a blueprint based on a natural-language prompt.

        Walks anchor resource types in priority order (journey > workflow_definition >
        automation_flow > schema > entity-backed types) and returns matches per
        anchor using each upstream API's text search. Suggestions are marked
        `is_root: true` so callers can pass `add_dependencies=true` to
        bulkAddBlueprintResources and have transitive dependencies resolved
        server-side — which means a single matched journey can stand in for its
        full product/schema/template bundle.

        No side effects on the blueprint — the caller persists the chosen resources
        via the existing create/bulk-add endpoints.

        Parameters
        ----------
        prompt : str
            Natural-language description of what to include.

        blueprint_id : typing.Optional[BlueprintId]
            When provided, suggestions are scoped as additions to this existing
            blueprint — resources already in it are excluded from the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SuggestBlueprintResourcesResponse]
            Suggested resources
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:suggest-resources",
            method="POST",
            json={
                "prompt": prompt,
                "blueprint_id": blueprint_id,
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
                    SuggestBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=SuggestBlueprintResourcesResponse,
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

    def add_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        *,
        id: BlueprintResourceId,
        type: ResourceNodeType,
        add_dependencies: typing.Optional[bool] = None,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        is_root: typing.Optional[bool] = OMIT,
        is_ready: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        is_disabled: typing.Optional[bool] = OMIT,
        hard_dependencies: typing.Optional[typing.Sequence[ResourceNodeType]] = OMIT,
        parent_resource_ids: typing.Optional[typing.Sequence[BlueprintResourceId]] = OMIT,
        depends_on_addresses: typing.Optional[typing.Sequence[str]] = OMIT,
        impact_on_install: typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]] = OMIT,
        impact_on_install_reason: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AddBlueprintResourceResponse]:
        """
        Add a resource to a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        id : BlueprintResourceId

        type : ResourceNodeType

        add_dependencies : typing.Optional[bool]
            Whether to add this resource dependencies to the blueprint automatically

        name : typing.Optional[str]

        address : typing.Optional[str]

        is_root : typing.Optional[bool]
            When a resource is marked as root, we'll be able to keep track of it's dependencies

        is_ready : typing.Optional[bool]
            when editing a blueprint, this indicates if the resource is ready to be exported and when installing a blueprint, this indicates if the resource is ready to be used

        is_hidden : typing.Optional[bool]
            When a resource is marked as hidden, it's used to hide it from the UI

        is_disabled : typing.Optional[bool]
            When a resource is marked as disabled, it will be skipped during export

        hard_dependencies : typing.Optional[typing.Sequence[ResourceNodeType]]

        parent_resource_ids : typing.Optional[typing.Sequence[BlueprintResourceId]]
            Used to automatically remove resources with hard dependencies and to block deletion of resources with hard dependencies

        depends_on_addresses : typing.Optional[typing.Sequence[str]]
            Terraform addresses this resource references (for dependency-aware ignore)

        impact_on_install : typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]]

        impact_on_install_reason : typing.Optional[typing.Sequence[str]]
            Fields causing the updates / internal updates on a resource install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AddBlueprintResourceResponse]
            Added Blueprint Resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources",
            method="POST",
            params={
                "add_dependencies": add_dependencies,
            },
            json={
                "id": id,
                "name": name,
                "type": type,
                "address": address,
                "is_root": is_root,
                "is_ready": is_ready,
                "is_hidden": is_hidden,
                "is_disabled": is_disabled,
                "hard_dependencies": hard_dependencies,
                "parent_resource_ids": parent_resource_ids,
                "depends_on_addresses": depends_on_addresses,
                "impact_on_install": impact_on_install,
                "impact_on_install_reason": impact_on_install_reason,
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
                    AddBlueprintResourceResponse,
                    parse_obj_as(
                        type_=AddBlueprintResourceResponse,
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

    def sync_dependencies(
        self,
        blueprint_id: BlueprintId,
        *,
        trigger: typing.Optional[SyncDependenciesRequestTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SyncDependenciesResponse]:
        """
        Sync dependencies of all root resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        trigger : typing.Optional[SyncDependenciesRequestTrigger]
            What initiated the sync. Automated triggers (`pre_sync`,
            `post_revert`) are side effects of an operation the activity
            feed already shows on its own row, so they are excluded from
            the audit log — same policy as validate/verify.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SyncDependenciesResponse]
            Dependencies sync job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources:syncDependencies",
            method="POST",
            params={
                "trigger": trigger,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SyncDependenciesResponse,
                    parse_obj_as(
                        type_=SyncDependenciesResponse,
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

    def bulk_add_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        add_dependencies: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkAddBlueprintResourcesResponse]:
        """
        Bulk Add resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : typing.Sequence[BlueprintResource]

        add_dependencies : typing.Optional[bool]
            Whether to add this resource dependencies to the blueprint automatically

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkAddBlueprintResourcesResponse]
            Bulk updated Blueprint Resources
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/bulk",
            method="POST",
            params={
                "add_dependencies": add_dependencies,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[BlueprintResource], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkAddBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=BulkAddBlueprintResourcesResponse,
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

    def bulk_update_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkUpdateBlueprintResourcesResponse]:
        """
        Bulk update resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : typing.Sequence[BlueprintResource]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkUpdateBlueprintResourcesResponse]
            Bulk updated Blueprint Resources
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/bulk",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[BlueprintResource], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkUpdateBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=BulkUpdateBlueprintResourcesResponse,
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

    def bulk_delete_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResourceId],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkDeleteBlueprintResourcesResponse]:
        """
        Bulk delete resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : typing.Sequence[BlueprintResourceId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkDeleteBlueprintResourcesResponse]
            Bulk deleted Blueprint Resources
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/bulk",
            method="DELETE",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkDeleteBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=BulkDeleteBlueprintResourcesResponse,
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

    def update_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        resource_id: BlueprintResourceId,
        *,
        id: BlueprintResourceId,
        type: ResourceNodeType,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        is_root: typing.Optional[bool] = OMIT,
        is_ready: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        is_disabled: typing.Optional[bool] = OMIT,
        hard_dependencies: typing.Optional[typing.Sequence[ResourceNodeType]] = OMIT,
        parent_resource_ids: typing.Optional[typing.Sequence[BlueprintResourceId]] = OMIT,
        depends_on_addresses: typing.Optional[typing.Sequence[str]] = OMIT,
        impact_on_install: typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]] = OMIT,
        impact_on_install_reason: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateBlueprintResourceResponse]:
        """
        Update a resource in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        resource_id : BlueprintResourceId

        id : BlueprintResourceId

        type : ResourceNodeType

        name : typing.Optional[str]

        address : typing.Optional[str]

        is_root : typing.Optional[bool]
            When a resource is marked as root, we'll be able to keep track of it's dependencies

        is_ready : typing.Optional[bool]
            when editing a blueprint, this indicates if the resource is ready to be exported and when installing a blueprint, this indicates if the resource is ready to be used

        is_hidden : typing.Optional[bool]
            When a resource is marked as hidden, it's used to hide it from the UI

        is_disabled : typing.Optional[bool]
            When a resource is marked as disabled, it will be skipped during export

        hard_dependencies : typing.Optional[typing.Sequence[ResourceNodeType]]

        parent_resource_ids : typing.Optional[typing.Sequence[BlueprintResourceId]]
            Used to automatically remove resources with hard dependencies and to block deletion of resources with hard dependencies

        depends_on_addresses : typing.Optional[typing.Sequence[str]]
            Terraform addresses this resource references (for dependency-aware ignore)

        impact_on_install : typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]]

        impact_on_install_reason : typing.Optional[typing.Sequence[str]]
            Fields causing the updates / internal updates on a resource install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateBlueprintResourceResponse]
            Updated Blueprint Resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/{encode_path_param(resource_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "type": type,
                "address": address,
                "is_root": is_root,
                "is_ready": is_ready,
                "is_hidden": is_hidden,
                "is_disabled": is_disabled,
                "hard_dependencies": hard_dependencies,
                "parent_resource_ids": parent_resource_ids,
                "depends_on_addresses": depends_on_addresses,
                "impact_on_install": impact_on_install,
                "impact_on_install_reason": impact_on_install_reason,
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
                    UpdateBlueprintResourceResponse,
                    parse_obj_as(
                        type_=UpdateBlueprintResourceResponse,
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

    def delete_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        resource_id: BlueprintResourceId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeleteBlueprintResourceResponse]:
        """
        Delete a resource from a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        resource_id : BlueprintResourceId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteBlueprintResourceResponse]
            Deleted Blueprint Resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/{encode_path_param(resource_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteBlueprintResourceResponse,
                    parse_obj_as(
                        type_=DeleteBlueprintResourceResponse,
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

    def publish_blueprint_v3(
        self,
        blueprint_id: BlueprintId,
        *,
        publish_to_marketplace: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PublishBlueprintV3Response]:
        """
        Starts an asynchronous V3 publication. The result is a signed, portable package; poll the existing blueprint job endpoint for completion.

        By default this only builds the package and stores it privately for download. Creating or
        overwriting the public marketplace listing is opt-in via `publish_to_marketplace`.

        Parameters
        ----------
        blueprint_id : BlueprintId

        publish_to_marketplace : typing.Optional[bool]
            When true, upload the package with public access and create or overwrite the
            blueprint's Webflow CMS listing. Leave unset for a download-only package build.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublishBlueprintV3Response]
            Blueprint export job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:publish",
            method="POST",
            json={
                "publish_to_marketplace": publish_to_marketplace,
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
                    PublishBlueprintV3Response,
                    parse_obj_as(
                        type_=PublishBlueprintV3Response,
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

    def pre_install_blueprint_v3(
        self,
        *,
        blueprint_file: str,
        source_blueprint_type: typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BlueprintPreview]:
        """
        Validates a signed V3 package and returns the destination-specific resource plan used by the install UI.

        Parameters
        ----------
        blueprint_file : str
            S3 key of a V3 blueprint package previously uploaded through uploadManifest

        source_blueprint_type : typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType]

        slug : typing.Optional[str]
            Marketplace slug to preserve across updates

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BlueprintPreview]
            Destination-specific V3 blueprint preview
        """
        _response = self._client_wrapper.httpx_client.request(
            "v3/blueprint-manifest/blueprints:pre-install",
            method="POST",
            json={
                "blueprint_file": blueprint_file,
                "source_blueprint_type": source_blueprint_type,
                "slug": slug,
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
                    BlueprintPreview,
                    parse_obj_as(
                        type_=BlueprintPreview,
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

    def install_blueprint_v3(
        self,
        *,
        destination_org_id: str,
        source_org_id: typing.Optional[str] = OMIT,
        source_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        source_blueprint_file: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        source_blueprint_type: typing.Optional[InstallBlueprintV3RequestSourceBlueprintType] = OMIT,
        options: typing.Optional[BlueprintInstallationJobOptions] = OMIT,
        slug: typing.Optional[str] = OMIT,
        auto_apply: typing.Optional[bool] = OMIT,
        session_credentials: typing.Optional[InstallBlueprintV3RequestSessionCredentials] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InstallBlueprintV3Response]:
        """
        Install a blueprint into a single destination org using the V3 engine (direct API
        calls, no Terraform). Creates resources in topological order with global ID
        replacement and supports checkpoint-based resume on failure.

        **Lifecycle (how to drive an install to completion):**
        1. `POST /v3/blueprint-manifest/blueprint:install` returns `{ job_id }` (202).
        2. Poll the job with `GET /v2/blueprint-manifest/jobs/{job_id}` — V3 jobs are
           served by the same v2 jobs endpoints as Terraform jobs and are identified by
           `sync_engine: "v3"`. Watch `status` and `resource_progress[]`.
        3. If `auto_apply` is `false` (default), the job pauses at
           `status: "WAITING_USER_ACTION"` after planning. Resume it with
           `POST /v2/blueprint-manifest/jobs/{job_id}:continue`.
        4. If `auto_apply` is `true`, the engine applies automatically after plan +
           snapshot — no `:continue` call is needed. This is what the bulk-install worker
           uses; to install into many orgs at once prefer `POST .../bulk-installs`.

        For cross-org installs, pass `destination_auth_token` (the destination org's
        token); reads use the caller's bearer token, writes use that token.

        Parameters
        ----------
        destination_org_id : str

        source_org_id : typing.Optional[str]

        source_blueprint_id : typing.Optional[BlueprintId]

        source_blueprint_file : typing.Optional[str]
            S3 key to the blueprint zip file

        destination_blueprint_id : typing.Optional[BlueprintId]

        destination_auth_token : typing.Optional[str]
            Auth token for the destination org. Required for cross-org installs where the caller's token belongs to the source org. Defaults to the caller's bearer token.

        source_blueprint_type : typing.Optional[InstallBlueprintV3RequestSourceBlueprintType]

        options : typing.Optional[BlueprintInstallationJobOptions]

        slug : typing.Optional[str]
            Slug for marketplace blueprint consistency

        auto_apply : typing.Optional[bool]
            When `true`, the install skips the manual plan-approval step and applies
            straight after plan + snapshot succeed (no `:continue` call needed).
            Defaults to `false`. Used internally by the bulk-install worker.

        session_credentials : typing.Optional[InstallBlueprintV3RequestSessionCredentials]
            Lets the install refresh the caller's session on its own, so a run that
            outlives the ~60 minute token lifetime continues without the user present.
            Held server-side for the job's lifetime, referenced from the state machine
            rather than embedded in it, and deleted when the job finishes.

            Optional. Without it an install that outruns its token pauses at
            `status: "REAUTH_REQUIRED"` and waits to be resumed through
            `POST /v2/blueprint-manifest/jobs/{job_id}:continue`.

            Bounded by the refresh token itself (18 hours), not unlimited.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InstallBlueprintV3Response]
            V3 install job started
        """
        _response = self._client_wrapper.httpx_client.request(
            "v3/blueprint-manifest/blueprint:install",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "source_blueprint_file": source_blueprint_file,
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "destination_auth_token": destination_auth_token,
                "source_blueprint_type": source_blueprint_type,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=BlueprintInstallationJobOptions, direction="write"
                ),
                "slug": slug,
                "auto_apply": auto_apply,
                "session_credentials": convert_and_respect_annotation_metadata(
                    object_=session_credentials,
                    annotation=InstallBlueprintV3RequestSessionCredentials,
                    direction="write",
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
                    InstallBlueprintV3Response,
                    parse_obj_as(
                        type_=InstallBlueprintV3Response,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def restore_blueprint_deployment_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestoreBlueprintDeploymentV3Response]:
        """
        Roll a deployment back to its pre-install state. Two phases:

          1. Upsert — re-applies the captured payloads via snapshot-api's
             `:restore` (server-side; runs config-engine.apply with captured
             target ids pre-seeded). Skipped for pure-create deployments
             whose snapshot was empty.
          2. Delete sweep — for lineage rows of this blueprint instance not
             present in the snapshot's captured set, deletes the live
             resource via the type's adapter. Co-ownership / drift /
             no-delete-capability skip the entry with the corresponding
             reason.

        Resolves `(blueprint_id, job_id)` to the entry in
        `Blueprint.deployments[]` and reads its `snapshot_id` and
        `destination_blueprint_id` — the caller never needs to handle
        snapshot ids directly.

        Async — returns 202 with a job id. Poll the job to track progress.
        The restore holds its own per-instance lock (`active_restore_job_id`),
        separate from `installation_status`. Starting a restore is rejected with
        409 when another restore already holds that lock, or when an install is
        running (`installation_status === 'IN_PROGRESS'`). Keeping the two locks
        distinct keeps installs and reverts decoupled: an in-flight or failed
        restore never overwrites `installation_status`, which keeps reflecting
        the actual install outcome (and drives the install badge in the
        Blueprints overview) throughout the revert.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestoreBlueprintDeploymentV3Response]
            Restore job started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}:restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreBlueprintDeploymentV3Response,
                    parse_obj_as(
                        type_=RestoreBlueprintDeploymentV3Response,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def get_restore_preview(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestoreOutcome]:
        """
        Computes what would happen if the user triggered a restore on this
        deployment, without performing any writes. The forecast uses the
        snapshot's captured resources (when present) plus the current lineage
        state plus per-adapter gates (co-ownership, no-delete-capability,
        heuristic-match, drift when wired).

        Idempotent and side-effect free. Safe to call repeatedly. The result
        may shift between calls if operators edit destination resources or
        another blueprint adopts a shared resource in the meantime.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId
            The install job whose deployment is being previewed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestoreOutcome]
            Predicted outcome. `failed`-action items are absent here — the
            preview can't forecast errors.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}/restore-preview",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreOutcome,
                    parse_obj_as(
                        type_=RestoreOutcome,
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

    def trigger_deployment_health_check_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        source_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeploymentHealthReport]:
        """
        Starts a read-only health scan of the resources this deployment's
        blueprint instance tracks in the destination org (see
        docs/rfcs/RFC-org-health-check.md, Phase 0). Checks:

          - live readability — every lineage-tracked resource is read back
            via its adapter; tracked-but-unreadable resources are flagged.
          - referential integrity — destination payloads containing
            unreplaced source-org ids, or references to tracked resources
            that are not readable.
          - install completeness — install operations whose final attempt
            ended `failed` or `skipped`, with their rejection reasons.

        Async — returns 202 immediately with a `running` report stub. Poll
        the health-report endpoint until `status` is `completed` or
        `failed`. Never mutates any resource.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId
            The install job whose deployment is being checked.

        source_org_id : typing.Optional[str]
            Source/sandbox org to deep-compare entity mappings against.

        source_auth_token : typing.Optional[str]
            Read token for the source org. Never persisted; used only for this scan.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeploymentHealthReport]
            Health check started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}:health-check",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_auth_token": source_auth_token,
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
                    DeploymentHealthReport,
                    parse_obj_as(
                        type_=DeploymentHealthReport,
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

    def get_deployment_health_report_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeploymentHealthReport]:
        """
        Returns the most recent health report produced for this deployment
        by the `:health-check` endpoint. Idempotent and side-effect free.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeploymentHealthReport]
            Latest health report
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}/health-report",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeploymentHealthReport,
                    parse_obj_as(
                        type_=DeploymentHealthReport,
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

    def get_blueprint_lineage_v3(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetBlueprintLineageV3Response]:
        """
        Returns the lineage registry entries for a blueprint's resources in the current org.
        Shows the mapping between source lineage IDs and target resource IDs.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetBlueprintLineageV3Response]
            Lineage entries for the blueprint
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/lineage",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBlueprintLineageV3Response,
                    parse_obj_as(
                        type_=GetBlueprintLineageV3Response,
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

    def create_bulk_install_v3(
        self,
        *,
        source_blueprint_id: BlueprintId,
        targets: typing.Sequence[BulkInstallTargetInput],
        source_org_id: typing.Optional[str] = OMIT,
        max_concurrency: typing.Optional[int] = OMIT,
        slug: typing.Optional[str] = OMIT,
        options: typing.Optional[BlueprintInstallationJobOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkInstall]:
        """
        Install one source blueprint into many destination organizations in a single
        request. The server schedules child V3 installs with `auto_apply=true` and caps
        active installs at `max_concurrency`. Per-target failures are isolated and
        retryable; they do not stop the remaining targets.

        Each target carries its own write-only `destination_auth_token` (org-scoped).
        Tokens are passed to the worker via Step Functions input only — they are never
        persisted in DynamoDB nor returned by any endpoint.

        Parameters
        ----------
        source_blueprint_id : BlueprintId

        targets : typing.Sequence[BulkInstallTargetInput]

        source_org_id : typing.Optional[str]
            The org that owns the source blueprint. Optional; defaults to the caller org and,
            if provided, must equal it — source reads use the caller's token, and the bulk job
            is owned/polled by the caller org. A different value is rejected with 400.

        max_concurrency : typing.Optional[int]
            Maximum number of concurrently active child installs.

        slug : typing.Optional[str]

        options : typing.Optional[BlueprintInstallationJobOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkInstall]
            Bulk install accepted and scheduled
        """
        _response = self._client_wrapper.httpx_client.request(
            "v3/blueprint-manifest/bulk-installs",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "max_concurrency": max_concurrency,
                "slug": slug,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=BlueprintInstallationJobOptions, direction="write"
                ),
                "targets": convert_and_respect_annotation_metadata(
                    object_=targets, annotation=typing.Sequence[BulkInstallTargetInput], direction="write"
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
                    BulkInstall,
                    parse_obj_as(
                        type_=BulkInstall,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_bulk_install_v3(
        self, bulk_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BulkInstall]:
        """
        Returns the bulk install parent with aggregate status and counts. Scoped by the
        caller org as `source_org_id`. Target rows are not included — use the targets
        endpoint to page through them.

        Parameters
        ----------
        bulk_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkInstall]
            Bulk install parent
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/bulk-installs/{encode_path_param(bulk_job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkInstall,
                    parse_obj_as(
                        type_=BulkInstall,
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

    def list_bulk_install_targets_v3(
        self,
        bulk_job_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkInstallTargetList]:
        """
        Pages through the bulk install's target rows. Each row hydrates its latest child
        install job (`job_ids.at(-1)`) with the standard V3 job shape (`events[]`,
        `resource_progress[]`) so callers can inspect per-resource progress and errors.

        Parameters
        ----------
        bulk_job_id : str

        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkInstallTargetList]
            A page of target rows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/bulk-installs/{encode_path_param(bulk_job_id)}/targets",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkInstallTargetList,
                    parse_obj_as(
                        type_=BulkInstallTargetList,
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

    def retry_bulk_install_target_v3(
        self,
        bulk_job_id: str,
        destination_org_id: str,
        *,
        destination_auth_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkInstallTarget]:
        """
        Retries a single failed target. Allowed only for `FAILED` and `PARTIAL_SUCCESS`
        targets. Starts a new child install with `auto_apply=true`, appends its job id to
        `job_ids`, and reuses the same target row. Only the destination auth token may be
        supplied for the new attempt; source/destination identifiers are immutable.

        Parameters
        ----------
        bulk_job_id : str

        destination_org_id : str

        destination_auth_token : str
            Write-only auth token for the destination org used for the new attempt.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkInstallTarget]
            Updated target row with hydrated latest child job
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/bulk-installs/{encode_path_param(bulk_job_id)}/targets/{encode_path_param(destination_org_id)}:retry",
            method="POST",
            json={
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
                    BulkInstallTarget,
                    parse_obj_as(
                        type_=BulkInstallTarget,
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
            if _response.status_code == 409:
                raise ConflictError(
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


class AsyncRawBlueprintsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_blueprints(
        self, *, archived: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListBlueprintsResponse]:
        """
        List Custom and Installed Blueprints

        Parameters
        ----------
        archived : typing.Optional[bool]
            Filter blueprints by archived status. If true, returns only archived blueprints. If false or not provided, returns only non-archived blueprints.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListBlueprintsResponse]
            Blueprints
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints",
            method="GET",
            params={
                "archived": archived,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListBlueprintsResponse,
                    parse_obj_as(
                        type_=ListBlueprintsResponse,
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

    async def create_blueprint(
        self, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Blueprint]:
        """
        Create a Blueprint

        Parameters
        ----------
        request : Blueprint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Blueprint]
            Created Blueprint
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Blueprint, direction="write"),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    async def list_installed_marketplace_blueprints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListInstalledMarketplaceBlueprintsResponse]:
        """
        List installed Marketplace Blueprints for the organization.
        When multiple blueprints have the same slug, returns only the most recently created one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListInstalledMarketplaceBlueprintsResponse]
            Installed Marketplace Blueprints
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:marketplace",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListInstalledMarketplaceBlueprintsResponse,
                    parse_obj_as(
                        type_=ListInstalledMarketplaceBlueprintsResponse,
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

    async def pre_install_blueprint(
        self,
        *,
        blueprint_file: typing.Optional[str] = OMIT,
        source_blueprint_type: typing.Optional[PreInstallBlueprintRequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BlueprintPreview]:
        """
        Pre-install a Blueprint based on a blueprint file. Format-agnostic: the engine is detected from the uploaded archive, so this endpoint accepts both Terraform exports and signed V3 packages. The returned preview's `sync_engine` says which install endpoint to call next. An archive that is neither a Terraform export nor a validly signed V3 package is rejected with 400.

        Parameters
        ----------
        blueprint_file : typing.Optional[str]
            URL to the blueprint zip file

        source_blueprint_type : typing.Optional[PreInstallBlueprintRequestSourceBlueprintType]

        slug : typing.Optional[str]
            Slug to enforce in this blueprint. Used in marketplace blueprints to keep it consistent with webflow.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintPreview]
            Blueprint preview data for UI display
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:pre-install",
            method="POST",
            json={
                "blueprint_file": blueprint_file,
                "source_blueprint_type": source_blueprint_type,
                "slug": slug,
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
                    BlueprintPreview,
                    parse_obj_as(
                        type_=BlueprintPreview,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_blueprint_preview(
        self, preview_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BlueprintPreview]:
        """
        Get Blueprint Preview by ID

        Parameters
        ----------
        preview_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintPreview]
            Blueprint Preview
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints:preview/{encode_path_param(preview_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BlueprintPreview,
                    parse_obj_as(
                        type_=BlueprintPreview,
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

    async def install_blueprint(
        self,
        *,
        mode: InstallBlueprintRequestMode,
        source_org_id: typing.Optional[str] = OMIT,
        source_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        source_blueprint_file: typing.Optional[str] = OMIT,
        destination_org_id: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        source_auth_token: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        options: typing.Optional[BlueprintInstallationJobOptions] = OMIT,
        source_blueprint_type: typing.Optional[InstallBlueprintRequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        auto_enable_features: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InstallBlueprintResponse]:
        """
        Kick off a new blueprint installation job. Returns 202 Accepted with Location header pointing to the job resource

        Parameters
        ----------
        mode : InstallBlueprintRequestMode
            Installation mode

        source_org_id : typing.Optional[str]

        source_blueprint_id : typing.Optional[BlueprintId]

        source_blueprint_file : typing.Optional[str]
            URL to the blueprint zip file

        destination_org_id : typing.Optional[str]

        destination_blueprint_id : typing.Optional[BlueprintId]

        source_auth_token : typing.Optional[str]
            Auth token with access to the source org. Required for cross-org auto-verification when the caller's bearer token belongs to the destination org.

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org. Defaults to the caller's bearer token.

        options : typing.Optional[BlueprintInstallationJobOptions]

        source_blueprint_type : typing.Optional[InstallBlueprintRequestSourceBlueprintType]

        slug : typing.Optional[str]
            Slug to enforce in this blueprint. Used in marketplace blueprints to keep it consistent with webflow.

        auto_enable_features : typing.Optional[bool]
            If true, automatically enable required features in the destination org before installing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InstallBlueprintResponse]
            Blueprint installation job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprint:install",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "source_blueprint_file": source_blueprint_file,
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "source_auth_token": source_auth_token,
                "destination_auth_token": destination_auth_token,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=BlueprintInstallationJobOptions, direction="write"
                ),
                "mode": mode,
                "source_blueprint_type": source_blueprint_type,
                "slug": slug,
                "auto_enable_features": auto_enable_features,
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
                    InstallBlueprintResponse,
                    parse_obj_as(
                        type_=InstallBlueprintResponse,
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

    async def get_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Blueprint]:
        """
        Get Blueprint by ID

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Blueprint]
            Blueprint
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    async def update_blueprint(
        self, blueprint_id: BlueprintId, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Blueprint]:
        """
        Update a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : Blueprint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Blueprint]
            Updated Blueprint
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}",
            method="PUT",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Blueprint, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    async def delete_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Blueprint]:
        """
        Delete a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Blueprint]
            Deleted Blueprint
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Blueprint,
                    parse_obj_as(
                        type_=Blueprint,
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

    async def add_blueprint_note(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BlueprintNote]:
        """
        Append an internal note to a blueprint. `id`, `created_at` and `created_by`
        are stamped server-side from the caller, so notes cannot be backdated or
        attributed to someone else. Existing notes are never modified.

        Parameters
        ----------
        blueprint_id : BlueprintId

        text : str
            Plain-text note body. Must not be blank.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintNote]
            The created note
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/notes",
            method="POST",
            json={
                "text": text,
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
                    BlueprintNote,
                    parse_obj_as(
                        type_=BlueprintNote,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_blueprint_note(
        self, blueprint_id: BlueprintId, note_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteBlueprintNoteResponse]:
        """
        Remove a single internal note from a blueprint.

        Parameters
        ----------
        blueprint_id : BlueprintId

        note_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteBlueprintNoteResponse]
            The blueprint's remaining notes
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/notes/{encode_path_param(note_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteBlueprintNoteResponse,
                    parse_obj_as(
                        type_=DeleteBlueprintNoteResponse,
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

    async def update_blueprint_note(
        self,
        blueprint_id: BlueprintId,
        note_id: str,
        *,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BlueprintNote]:
        """
        Rewrite the text of an existing internal note. The note keeps its position in
        the list along with `created_at` and `created_by`, so an edit cannot reassign
        authorship; `updated_at` is stamped server-side.

        Parameters
        ----------
        blueprint_id : BlueprintId

        note_id : str

        text : str
            Plain-text note body. Must not be blank.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintNote]
            The updated note
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/notes/{encode_path_param(note_id)}",
            method="PATCH",
            json={
                "text": text,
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
                    BlueprintNote,
                    parse_obj_as(
                        type_=BlueprintNote,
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

    async def validate_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ValidateBlueprintResponse]:
        """
        Start a blueprint validation job. Validates Terraform for the blueprint (all types).
        Returns 202 Accepted with job_id. Poll GET /jobs/{job_id} for status, valid, and errors.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ValidateBlueprintResponse]
            Validation job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/validate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ValidateBlueprintResponse,
                    parse_obj_as(
                        type_=ValidateBlueprintResponse,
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

    async def verify_blueprint(
        self,
        blueprint_id: BlueprintId,
        *,
        source_org_id: str,
        source_blueprint_id: BlueprintId,
        destination_org_id: str,
        destination_blueprint_id: BlueprintId,
        source_auth_token: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        installation_job_id: typing.Optional[BlueprintJobId] = OMIT,
        sync_engine: typing.Optional[VerifyBlueprintRequestSyncEngine] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VerifyBlueprintResponse]:
        """
        Start a blueprint verification job. Compares resource configurations between a source org
        and a destination org to verify that a sync/install was successful.
        Returns 202 Accepted with job_id. Poll GET /jobs/{job_id} for status, summary, and resource_results.

        Parameters
        ----------
        blueprint_id : BlueprintId

        source_org_id : str
            Organization ID of the source org

        source_blueprint_id : BlueprintId

        destination_org_id : str
            Organization ID of the destination org

        destination_blueprint_id : BlueprintId

        source_auth_token : typing.Optional[str]
            Auth token with access to the source org (e.g. pipeline token). If not provided, the caller's bearer token is used for both orgs.

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org. Required for cross-org verification when the caller token only has access to the source org. If not provided, the caller's bearer token is used for both orgs.

        installation_job_id : typing.Optional[BlueprintJobId]
            Optional install job this verification is checking. If omitted, the latest destination blueprint installation job is used when available.

        sync_engine : typing.Optional[VerifyBlueprintRequestSyncEngine]
            Optional install engine hint. Usually inferred from installation_job_id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerifyBlueprintResponse]
            Verification job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:verify",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "source_auth_token": source_auth_token,
                "destination_auth_token": destination_auth_token,
                "installation_job_id": installation_job_id,
                "sync_engine": sync_engine,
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
                    VerifyBlueprintResponse,
                    parse_obj_as(
                        type_=VerifyBlueprintResponse,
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

    async def export_blueprint(
        self,
        blueprint_id: BlueprintId,
        *,
        destination_org_id: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[str] = OMIT,
        validate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExportBlueprintResponse]:
        """
        Kick off a new blueprint export job. Returns 202 Accepted with Location header pointing to the job resource.

        Parameters
        ----------
        blueprint_id : BlueprintId

        destination_org_id : typing.Optional[str]

        destination_blueprint_id : typing.Optional[str]

        validate : typing.Optional[bool]
            When true, run terraform validate before creating the export zip. If validation fails, the job will be marked as FAILED with errors.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExportBlueprintResponse]
            Blueprint export job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:export",
            method="POST",
            json={
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "validate": validate,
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
                    ExportBlueprintResponse,
                    parse_obj_as(
                        type_=ExportBlueprintResponse,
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

    async def list_marketplace_slugs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListMarketplaceSlugsResponse]:
        """
        List all available marketplace blueprint slugs from Webflow CMS.
        Returns cached results when available.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListMarketplaceSlugsResponse]
            List of marketplace slugs
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/marketplace/slugs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMarketplaceSlugsResponse,
                    parse_obj_as(
                        type_=ListMarketplaceSlugsResponse,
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

    async def publish_blueprint(
        self,
        *,
        blueprint_id: BlueprintId,
        slug: str,
        version: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PublishBlueprintResponse]:
        """
        Publish a blueprint to the marketplace. Exports the blueprint, uploads it to file-api with public access, and updates the Webflow CMS listing.

        Parameters
        ----------
        blueprint_id : BlueprintId

        slug : str
            The marketplace installation slug for the Webflow CMS item

        version : typing.Optional[str]
            The version string to set on the marketplace CMS item (e.g. "1.0.0")

        name : typing.Optional[str]
            The display name for the blueprint on the marketplace CMS item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublishBlueprintResponse]
            Blueprint publish job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:publish",
            method="POST",
            json={
                "blueprint_id": blueprint_id,
                "slug": slug,
                "version": version,
                "name": name,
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
                    PublishBlueprintResponse,
                    parse_obj_as(
                        type_=PublishBlueprintResponse,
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

    async def format_blueprint_description(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FormatBlueprintDescriptionResponse]:
        """
        Format a blueprint description as markdown using AI.

        Parameters
        ----------
        blueprint_id : BlueprintId

        text : str
            Plain text to format as markdown

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FormatBlueprintDescriptionResponse]
            Successfully formatted description
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:format-description",
            method="POST",
            json={
                "text": text,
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
                    FormatBlueprintDescriptionResponse,
                    parse_obj_as(
                        type_=FormatBlueprintDescriptionResponse,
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

    async def suggest_blueprint_resources(
        self,
        *,
        prompt: str,
        blueprint_id: typing.Optional[BlueprintId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SuggestBlueprintResourcesResponse]:
        """
        Suggest resources to add to a blueprint based on a natural-language prompt.

        Walks anchor resource types in priority order (journey > workflow_definition >
        automation_flow > schema > entity-backed types) and returns matches per
        anchor using each upstream API's text search. Suggestions are marked
        `is_root: true` so callers can pass `add_dependencies=true` to
        bulkAddBlueprintResources and have transitive dependencies resolved
        server-side — which means a single matched journey can stand in for its
        full product/schema/template bundle.

        No side effects on the blueprint — the caller persists the chosen resources
        via the existing create/bulk-add endpoints.

        Parameters
        ----------
        prompt : str
            Natural-language description of what to include.

        blueprint_id : typing.Optional[BlueprintId]
            When provided, suggestions are scoped as additions to this existing
            blueprint — resources already in it are excluded from the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SuggestBlueprintResourcesResponse]
            Suggested resources
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/blueprint-manifest/blueprints:suggest-resources",
            method="POST",
            json={
                "prompt": prompt,
                "blueprint_id": blueprint_id,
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
                    SuggestBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=SuggestBlueprintResourcesResponse,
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

    async def add_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        *,
        id: BlueprintResourceId,
        type: ResourceNodeType,
        add_dependencies: typing.Optional[bool] = None,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        is_root: typing.Optional[bool] = OMIT,
        is_ready: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        is_disabled: typing.Optional[bool] = OMIT,
        hard_dependencies: typing.Optional[typing.Sequence[ResourceNodeType]] = OMIT,
        parent_resource_ids: typing.Optional[typing.Sequence[BlueprintResourceId]] = OMIT,
        depends_on_addresses: typing.Optional[typing.Sequence[str]] = OMIT,
        impact_on_install: typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]] = OMIT,
        impact_on_install_reason: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AddBlueprintResourceResponse]:
        """
        Add a resource to a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        id : BlueprintResourceId

        type : ResourceNodeType

        add_dependencies : typing.Optional[bool]
            Whether to add this resource dependencies to the blueprint automatically

        name : typing.Optional[str]

        address : typing.Optional[str]

        is_root : typing.Optional[bool]
            When a resource is marked as root, we'll be able to keep track of it's dependencies

        is_ready : typing.Optional[bool]
            when editing a blueprint, this indicates if the resource is ready to be exported and when installing a blueprint, this indicates if the resource is ready to be used

        is_hidden : typing.Optional[bool]
            When a resource is marked as hidden, it's used to hide it from the UI

        is_disabled : typing.Optional[bool]
            When a resource is marked as disabled, it will be skipped during export

        hard_dependencies : typing.Optional[typing.Sequence[ResourceNodeType]]

        parent_resource_ids : typing.Optional[typing.Sequence[BlueprintResourceId]]
            Used to automatically remove resources with hard dependencies and to block deletion of resources with hard dependencies

        depends_on_addresses : typing.Optional[typing.Sequence[str]]
            Terraform addresses this resource references (for dependency-aware ignore)

        impact_on_install : typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]]

        impact_on_install_reason : typing.Optional[typing.Sequence[str]]
            Fields causing the updates / internal updates on a resource install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AddBlueprintResourceResponse]
            Added Blueprint Resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources",
            method="POST",
            params={
                "add_dependencies": add_dependencies,
            },
            json={
                "id": id,
                "name": name,
                "type": type,
                "address": address,
                "is_root": is_root,
                "is_ready": is_ready,
                "is_hidden": is_hidden,
                "is_disabled": is_disabled,
                "hard_dependencies": hard_dependencies,
                "parent_resource_ids": parent_resource_ids,
                "depends_on_addresses": depends_on_addresses,
                "impact_on_install": impact_on_install,
                "impact_on_install_reason": impact_on_install_reason,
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
                    AddBlueprintResourceResponse,
                    parse_obj_as(
                        type_=AddBlueprintResourceResponse,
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

    async def sync_dependencies(
        self,
        blueprint_id: BlueprintId,
        *,
        trigger: typing.Optional[SyncDependenciesRequestTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SyncDependenciesResponse]:
        """
        Sync dependencies of all root resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        trigger : typing.Optional[SyncDependenciesRequestTrigger]
            What initiated the sync. Automated triggers (`pre_sync`,
            `post_revert`) are side effects of an operation the activity
            feed already shows on its own row, so they are excluded from
            the audit log — same policy as validate/verify.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SyncDependenciesResponse]
            Dependencies sync job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources:syncDependencies",
            method="POST",
            params={
                "trigger": trigger,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SyncDependenciesResponse,
                    parse_obj_as(
                        type_=SyncDependenciesResponse,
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

    async def bulk_add_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        add_dependencies: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkAddBlueprintResourcesResponse]:
        """
        Bulk Add resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : typing.Sequence[BlueprintResource]

        add_dependencies : typing.Optional[bool]
            Whether to add this resource dependencies to the blueprint automatically

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkAddBlueprintResourcesResponse]
            Bulk updated Blueprint Resources
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/bulk",
            method="POST",
            params={
                "add_dependencies": add_dependencies,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[BlueprintResource], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkAddBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=BulkAddBlueprintResourcesResponse,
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

    async def bulk_update_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkUpdateBlueprintResourcesResponse]:
        """
        Bulk update resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : typing.Sequence[BlueprintResource]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkUpdateBlueprintResourcesResponse]
            Bulk updated Blueprint Resources
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/bulk",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[BlueprintResource], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkUpdateBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=BulkUpdateBlueprintResourcesResponse,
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

    async def bulk_delete_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResourceId],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkDeleteBlueprintResourcesResponse]:
        """
        Bulk delete resources in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request : typing.Sequence[BlueprintResourceId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkDeleteBlueprintResourcesResponse]
            Bulk deleted Blueprint Resources
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/bulk",
            method="DELETE",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkDeleteBlueprintResourcesResponse,
                    parse_obj_as(
                        type_=BulkDeleteBlueprintResourcesResponse,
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

    async def update_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        resource_id: BlueprintResourceId,
        *,
        id: BlueprintResourceId,
        type: ResourceNodeType,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        is_root: typing.Optional[bool] = OMIT,
        is_ready: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        is_disabled: typing.Optional[bool] = OMIT,
        hard_dependencies: typing.Optional[typing.Sequence[ResourceNodeType]] = OMIT,
        parent_resource_ids: typing.Optional[typing.Sequence[BlueprintResourceId]] = OMIT,
        depends_on_addresses: typing.Optional[typing.Sequence[str]] = OMIT,
        impact_on_install: typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]] = OMIT,
        impact_on_install_reason: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateBlueprintResourceResponse]:
        """
        Update a resource in a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        resource_id : BlueprintResourceId

        id : BlueprintResourceId

        type : ResourceNodeType

        name : typing.Optional[str]

        address : typing.Optional[str]

        is_root : typing.Optional[bool]
            When a resource is marked as root, we'll be able to keep track of it's dependencies

        is_ready : typing.Optional[bool]
            when editing a blueprint, this indicates if the resource is ready to be exported and when installing a blueprint, this indicates if the resource is ready to be used

        is_hidden : typing.Optional[bool]
            When a resource is marked as hidden, it's used to hide it from the UI

        is_disabled : typing.Optional[bool]
            When a resource is marked as disabled, it will be skipped during export

        hard_dependencies : typing.Optional[typing.Sequence[ResourceNodeType]]

        parent_resource_ids : typing.Optional[typing.Sequence[BlueprintResourceId]]
            Used to automatically remove resources with hard dependencies and to block deletion of resources with hard dependencies

        depends_on_addresses : typing.Optional[typing.Sequence[str]]
            Terraform addresses this resource references (for dependency-aware ignore)

        impact_on_install : typing.Optional[typing.Sequence[BlueprintResourceImpactOnInstallItem]]

        impact_on_install_reason : typing.Optional[typing.Sequence[str]]
            Fields causing the updates / internal updates on a resource install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateBlueprintResourceResponse]
            Updated Blueprint Resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/{encode_path_param(resource_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "type": type,
                "address": address,
                "is_root": is_root,
                "is_ready": is_ready,
                "is_hidden": is_hidden,
                "is_disabled": is_disabled,
                "hard_dependencies": hard_dependencies,
                "parent_resource_ids": parent_resource_ids,
                "depends_on_addresses": depends_on_addresses,
                "impact_on_install": impact_on_install,
                "impact_on_install_reason": impact_on_install_reason,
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
                    UpdateBlueprintResourceResponse,
                    parse_obj_as(
                        type_=UpdateBlueprintResourceResponse,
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

    async def delete_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        resource_id: BlueprintResourceId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeleteBlueprintResourceResponse]:
        """
        Delete a resource from a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        resource_id : BlueprintResourceId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteBlueprintResourceResponse]
            Deleted Blueprint Resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/resources/{encode_path_param(resource_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteBlueprintResourceResponse,
                    parse_obj_as(
                        type_=DeleteBlueprintResourceResponse,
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

    async def publish_blueprint_v3(
        self,
        blueprint_id: BlueprintId,
        *,
        publish_to_marketplace: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PublishBlueprintV3Response]:
        """
        Starts an asynchronous V3 publication. The result is a signed, portable package; poll the existing blueprint job endpoint for completion.

        By default this only builds the package and stores it privately for download. Creating or
        overwriting the public marketplace listing is opt-in via `publish_to_marketplace`.

        Parameters
        ----------
        blueprint_id : BlueprintId

        publish_to_marketplace : typing.Optional[bool]
            When true, upload the package with public access and create or overwrite the
            blueprint's Webflow CMS listing. Leave unset for a download-only package build.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublishBlueprintV3Response]
            Blueprint export job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}:publish",
            method="POST",
            json={
                "publish_to_marketplace": publish_to_marketplace,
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
                    PublishBlueprintV3Response,
                    parse_obj_as(
                        type_=PublishBlueprintV3Response,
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

    async def pre_install_blueprint_v3(
        self,
        *,
        blueprint_file: str,
        source_blueprint_type: typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BlueprintPreview]:
        """
        Validates a signed V3 package and returns the destination-specific resource plan used by the install UI.

        Parameters
        ----------
        blueprint_file : str
            S3 key of a V3 blueprint package previously uploaded through uploadManifest

        source_blueprint_type : typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType]

        slug : typing.Optional[str]
            Marketplace slug to preserve across updates

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BlueprintPreview]
            Destination-specific V3 blueprint preview
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v3/blueprint-manifest/blueprints:pre-install",
            method="POST",
            json={
                "blueprint_file": blueprint_file,
                "source_blueprint_type": source_blueprint_type,
                "slug": slug,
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
                    BlueprintPreview,
                    parse_obj_as(
                        type_=BlueprintPreview,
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

    async def install_blueprint_v3(
        self,
        *,
        destination_org_id: str,
        source_org_id: typing.Optional[str] = OMIT,
        source_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        source_blueprint_file: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[BlueprintId] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        source_blueprint_type: typing.Optional[InstallBlueprintV3RequestSourceBlueprintType] = OMIT,
        options: typing.Optional[BlueprintInstallationJobOptions] = OMIT,
        slug: typing.Optional[str] = OMIT,
        auto_apply: typing.Optional[bool] = OMIT,
        session_credentials: typing.Optional[InstallBlueprintV3RequestSessionCredentials] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InstallBlueprintV3Response]:
        """
        Install a blueprint into a single destination org using the V3 engine (direct API
        calls, no Terraform). Creates resources in topological order with global ID
        replacement and supports checkpoint-based resume on failure.

        **Lifecycle (how to drive an install to completion):**
        1. `POST /v3/blueprint-manifest/blueprint:install` returns `{ job_id }` (202).
        2. Poll the job with `GET /v2/blueprint-manifest/jobs/{job_id}` — V3 jobs are
           served by the same v2 jobs endpoints as Terraform jobs and are identified by
           `sync_engine: "v3"`. Watch `status` and `resource_progress[]`.
        3. If `auto_apply` is `false` (default), the job pauses at
           `status: "WAITING_USER_ACTION"` after planning. Resume it with
           `POST /v2/blueprint-manifest/jobs/{job_id}:continue`.
        4. If `auto_apply` is `true`, the engine applies automatically after plan +
           snapshot — no `:continue` call is needed. This is what the bulk-install worker
           uses; to install into many orgs at once prefer `POST .../bulk-installs`.

        For cross-org installs, pass `destination_auth_token` (the destination org's
        token); reads use the caller's bearer token, writes use that token.

        Parameters
        ----------
        destination_org_id : str

        source_org_id : typing.Optional[str]

        source_blueprint_id : typing.Optional[BlueprintId]

        source_blueprint_file : typing.Optional[str]
            S3 key to the blueprint zip file

        destination_blueprint_id : typing.Optional[BlueprintId]

        destination_auth_token : typing.Optional[str]
            Auth token for the destination org. Required for cross-org installs where the caller's token belongs to the source org. Defaults to the caller's bearer token.

        source_blueprint_type : typing.Optional[InstallBlueprintV3RequestSourceBlueprintType]

        options : typing.Optional[BlueprintInstallationJobOptions]

        slug : typing.Optional[str]
            Slug for marketplace blueprint consistency

        auto_apply : typing.Optional[bool]
            When `true`, the install skips the manual plan-approval step and applies
            straight after plan + snapshot succeed (no `:continue` call needed).
            Defaults to `false`. Used internally by the bulk-install worker.

        session_credentials : typing.Optional[InstallBlueprintV3RequestSessionCredentials]
            Lets the install refresh the caller's session on its own, so a run that
            outlives the ~60 minute token lifetime continues without the user present.
            Held server-side for the job's lifetime, referenced from the state machine
            rather than embedded in it, and deleted when the job finishes.

            Optional. Without it an install that outruns its token pauses at
            `status: "REAUTH_REQUIRED"` and waits to be resumed through
            `POST /v2/blueprint-manifest/jobs/{job_id}:continue`.

            Bounded by the refresh token itself (18 hours), not unlimited.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InstallBlueprintV3Response]
            V3 install job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v3/blueprint-manifest/blueprint:install",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "source_blueprint_file": source_blueprint_file,
                "destination_org_id": destination_org_id,
                "destination_blueprint_id": destination_blueprint_id,
                "destination_auth_token": destination_auth_token,
                "source_blueprint_type": source_blueprint_type,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=BlueprintInstallationJobOptions, direction="write"
                ),
                "slug": slug,
                "auto_apply": auto_apply,
                "session_credentials": convert_and_respect_annotation_metadata(
                    object_=session_credentials,
                    annotation=InstallBlueprintV3RequestSessionCredentials,
                    direction="write",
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
                    InstallBlueprintV3Response,
                    parse_obj_as(
                        type_=InstallBlueprintV3Response,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def restore_blueprint_deployment_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestoreBlueprintDeploymentV3Response]:
        """
        Roll a deployment back to its pre-install state. Two phases:

          1. Upsert — re-applies the captured payloads via snapshot-api's
             `:restore` (server-side; runs config-engine.apply with captured
             target ids pre-seeded). Skipped for pure-create deployments
             whose snapshot was empty.
          2. Delete sweep — for lineage rows of this blueprint instance not
             present in the snapshot's captured set, deletes the live
             resource via the type's adapter. Co-ownership / drift /
             no-delete-capability skip the entry with the corresponding
             reason.

        Resolves `(blueprint_id, job_id)` to the entry in
        `Blueprint.deployments[]` and reads its `snapshot_id` and
        `destination_blueprint_id` — the caller never needs to handle
        snapshot ids directly.

        Async — returns 202 with a job id. Poll the job to track progress.
        The restore holds its own per-instance lock (`active_restore_job_id`),
        separate from `installation_status`. Starting a restore is rejected with
        409 when another restore already holds that lock, or when an install is
        running (`installation_status === 'IN_PROGRESS'`). Keeping the two locks
        distinct keeps installs and reverts decoupled: an in-flight or failed
        restore never overwrites `installation_status`, which keeps reflecting
        the actual install outcome (and drives the install badge in the
        Blueprints overview) throughout the revert.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestoreBlueprintDeploymentV3Response]
            Restore job started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}:restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreBlueprintDeploymentV3Response,
                    parse_obj_as(
                        type_=RestoreBlueprintDeploymentV3Response,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def get_restore_preview(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestoreOutcome]:
        """
        Computes what would happen if the user triggered a restore on this
        deployment, without performing any writes. The forecast uses the
        snapshot's captured resources (when present) plus the current lineage
        state plus per-adapter gates (co-ownership, no-delete-capability,
        heuristic-match, drift when wired).

        Idempotent and side-effect free. Safe to call repeatedly. The result
        may shift between calls if operators edit destination resources or
        another blueprint adopts a shared resource in the meantime.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId
            The install job whose deployment is being previewed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestoreOutcome]
            Predicted outcome. `failed`-action items are absent here — the
            preview can't forecast errors.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}/restore-preview",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreOutcome,
                    parse_obj_as(
                        type_=RestoreOutcome,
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

    async def trigger_deployment_health_check_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        source_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeploymentHealthReport]:
        """
        Starts a read-only health scan of the resources this deployment's
        blueprint instance tracks in the destination org (see
        docs/rfcs/RFC-org-health-check.md, Phase 0). Checks:

          - live readability — every lineage-tracked resource is read back
            via its adapter; tracked-but-unreadable resources are flagged.
          - referential integrity — destination payloads containing
            unreplaced source-org ids, or references to tracked resources
            that are not readable.
          - install completeness — install operations whose final attempt
            ended `failed` or `skipped`, with their rejection reasons.

        Async — returns 202 immediately with a `running` report stub. Poll
        the health-report endpoint until `status` is `completed` or
        `failed`. Never mutates any resource.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId
            The install job whose deployment is being checked.

        source_org_id : typing.Optional[str]
            Source/sandbox org to deep-compare entity mappings against.

        source_auth_token : typing.Optional[str]
            Read token for the source org. Never persisted; used only for this scan.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeploymentHealthReport]
            Health check started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}:health-check",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_auth_token": source_auth_token,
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
                    DeploymentHealthReport,
                    parse_obj_as(
                        type_=DeploymentHealthReport,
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

    async def get_deployment_health_report_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeploymentHealthReport]:
        """
        Returns the most recent health report produced for this deployment
        by the `:health-check` endpoint. Idempotent and side-effect free.

        Parameters
        ----------
        blueprint_id : BlueprintId

        job_id : BlueprintJobId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeploymentHealthReport]
            Latest health report
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/deployments/{encode_path_param(job_id)}/health-report",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeploymentHealthReport,
                    parse_obj_as(
                        type_=DeploymentHealthReport,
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

    async def get_blueprint_lineage_v3(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetBlueprintLineageV3Response]:
        """
        Returns the lineage registry entries for a blueprint's resources in the current org.
        Shows the mapping between source lineage IDs and target resource IDs.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetBlueprintLineageV3Response]
            Lineage entries for the blueprint
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/blueprints/{encode_path_param(blueprint_id)}/lineage",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBlueprintLineageV3Response,
                    parse_obj_as(
                        type_=GetBlueprintLineageV3Response,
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

    async def create_bulk_install_v3(
        self,
        *,
        source_blueprint_id: BlueprintId,
        targets: typing.Sequence[BulkInstallTargetInput],
        source_org_id: typing.Optional[str] = OMIT,
        max_concurrency: typing.Optional[int] = OMIT,
        slug: typing.Optional[str] = OMIT,
        options: typing.Optional[BlueprintInstallationJobOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkInstall]:
        """
        Install one source blueprint into many destination organizations in a single
        request. The server schedules child V3 installs with `auto_apply=true` and caps
        active installs at `max_concurrency`. Per-target failures are isolated and
        retryable; they do not stop the remaining targets.

        Each target carries its own write-only `destination_auth_token` (org-scoped).
        Tokens are passed to the worker via Step Functions input only — they are never
        persisted in DynamoDB nor returned by any endpoint.

        Parameters
        ----------
        source_blueprint_id : BlueprintId

        targets : typing.Sequence[BulkInstallTargetInput]

        source_org_id : typing.Optional[str]
            The org that owns the source blueprint. Optional; defaults to the caller org and,
            if provided, must equal it — source reads use the caller's token, and the bulk job
            is owned/polled by the caller org. A different value is rejected with 400.

        max_concurrency : typing.Optional[int]
            Maximum number of concurrently active child installs.

        slug : typing.Optional[str]

        options : typing.Optional[BlueprintInstallationJobOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkInstall]
            Bulk install accepted and scheduled
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v3/blueprint-manifest/bulk-installs",
            method="POST",
            json={
                "source_org_id": source_org_id,
                "source_blueprint_id": source_blueprint_id,
                "max_concurrency": max_concurrency,
                "slug": slug,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=BlueprintInstallationJobOptions, direction="write"
                ),
                "targets": convert_and_respect_annotation_metadata(
                    object_=targets, annotation=typing.Sequence[BulkInstallTargetInput], direction="write"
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
                    BulkInstall,
                    parse_obj_as(
                        type_=BulkInstall,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_bulk_install_v3(
        self, bulk_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BulkInstall]:
        """
        Returns the bulk install parent with aggregate status and counts. Scoped by the
        caller org as `source_org_id`. Target rows are not included — use the targets
        endpoint to page through them.

        Parameters
        ----------
        bulk_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkInstall]
            Bulk install parent
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/bulk-installs/{encode_path_param(bulk_job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkInstall,
                    parse_obj_as(
                        type_=BulkInstall,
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

    async def list_bulk_install_targets_v3(
        self,
        bulk_job_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkInstallTargetList]:
        """
        Pages through the bulk install's target rows. Each row hydrates its latest child
        install job (`job_ids.at(-1)`) with the standard V3 job shape (`events[]`,
        `resource_progress[]`) so callers can inspect per-resource progress and errors.

        Parameters
        ----------
        bulk_job_id : str

        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkInstallTargetList]
            A page of target rows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/bulk-installs/{encode_path_param(bulk_job_id)}/targets",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkInstallTargetList,
                    parse_obj_as(
                        type_=BulkInstallTargetList,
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

    async def retry_bulk_install_target_v3(
        self,
        bulk_job_id: str,
        destination_org_id: str,
        *,
        destination_auth_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkInstallTarget]:
        """
        Retries a single failed target. Allowed only for `FAILED` and `PARTIAL_SUCCESS`
        targets. Starts a new child install with `auto_apply=true`, appends its job id to
        `job_ids`, and reuses the same target row. Only the destination auth token may be
        supplied for the new attempt; source/destination identifiers are immutable.

        Parameters
        ----------
        bulk_job_id : str

        destination_org_id : str

        destination_auth_token : str
            Write-only auth token for the destination org used for the new attempt.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkInstallTarget]
            Updated target row with hydrated latest child job
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v3/blueprint-manifest/bulk-installs/{encode_path_param(bulk_job_id)}/targets/{encode_path_param(destination_org_id)}:retry",
            method="POST",
            json={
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
                    BulkInstallTarget,
                    parse_obj_as(
                        type_=BulkInstallTarget,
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
            if _response.status_code == 409:
                raise ConflictError(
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
