

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawBlueprintsClient, RawBlueprintsClient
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


OMIT = typing.cast(typing.Any, ...)


class BlueprintsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBlueprintsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBlueprintsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBlueprintsClient
        """
        return self._raw_client

    def list_blueprints(
        self, *, archived: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ListBlueprintsResponse:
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
        ListBlueprintsResponse
            Blueprints

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.list_blueprints()
        """
        _response = self._raw_client.list_blueprints(archived=archived, request_options=request_options)
        return _response.data

    def create_blueprint(
        self, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
        """
        Create a Blueprint

        Parameters
        ----------
        request : Blueprint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blueprint
            Created Blueprint

        Examples
        --------
        from fern import CustomBlueprint, CustomBlueprintSourceType, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.create_blueprint(
            request=CustomBlueprint(
                title="title",
                source_type=CustomBlueprintSourceType.CUSTOM,
            ),
        )
        """
        _response = self._raw_client.create_blueprint(request=request, request_options=request_options)
        return _response.data

    def list_installed_marketplace_blueprints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListInstalledMarketplaceBlueprintsResponse:
        """
        List installed Marketplace Blueprints for the organization.
        When multiple blueprints have the same slug, returns only the most recently created one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListInstalledMarketplaceBlueprintsResponse
            Installed Marketplace Blueprints

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.list_installed_marketplace_blueprints()
        """
        _response = self._raw_client.list_installed_marketplace_blueprints(request_options=request_options)
        return _response.data

    def pre_install_blueprint(
        self,
        *,
        blueprint_file: typing.Optional[str] = OMIT,
        source_blueprint_type: typing.Optional[PreInstallBlueprintRequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintPreview:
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
        BlueprintPreview
            Blueprint preview data for UI display

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.pre_install_blueprint()
        """
        _response = self._raw_client.pre_install_blueprint(
            blueprint_file=blueprint_file,
            source_blueprint_type=source_blueprint_type,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

    def get_blueprint_preview(
        self, preview_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintPreview:
        """
        Get Blueprint Preview by ID

        Parameters
        ----------
        preview_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintPreview
            Blueprint Preview

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.get_blueprint_preview(
            preview_id="preview_id",
        )
        """
        _response = self._raw_client.get_blueprint_preview(preview_id, request_options=request_options)
        return _response.data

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
    ) -> InstallBlueprintResponse:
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
        InstallBlueprintResponse
            Blueprint installation job started

        Examples
        --------
        from fern.blueprints import InstallBlueprintRequestMode

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.install_blueprint(
            mode=InstallBlueprintRequestMode.SIMPLE,
        )
        """
        _response = self._raw_client.install_blueprint(
            mode=mode,
            source_org_id=source_org_id,
            source_blueprint_id=source_blueprint_id,
            source_blueprint_file=source_blueprint_file,
            destination_org_id=destination_org_id,
            destination_blueprint_id=destination_blueprint_id,
            source_auth_token=source_auth_token,
            destination_auth_token=destination_auth_token,
            options=options,
            source_blueprint_type=source_blueprint_type,
            slug=slug,
            auto_enable_features=auto_enable_features,
            request_options=request_options,
        )
        return _response.data

    def get_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
        """
        Get Blueprint by ID

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blueprint
            Blueprint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.get_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.get_blueprint(blueprint_id, request_options=request_options)
        return _response.data

    def update_blueprint(
        self, blueprint_id: BlueprintId, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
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
        Blueprint
            Updated Blueprint

        Examples
        --------
        from fern import CustomBlueprint, CustomBlueprintSourceType, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.update_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            request=CustomBlueprint(
                title="title",
                source_type=CustomBlueprintSourceType.CUSTOM,
            ),
        )
        """
        _response = self._raw_client.update_blueprint(blueprint_id, request=request, request_options=request_options)
        return _response.data

    def delete_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
        """
        Delete a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blueprint
            Deleted Blueprint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.delete_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.delete_blueprint(blueprint_id, request_options=request_options)
        return _response.data

    def add_blueprint_note(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintNote:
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
        BlueprintNote
            The created note

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.add_blueprint_note(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            text="text",
        )
        """
        _response = self._raw_client.add_blueprint_note(blueprint_id, text=text, request_options=request_options)
        return _response.data

    def delete_blueprint_note(
        self, blueprint_id: BlueprintId, note_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteBlueprintNoteResponse:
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
        DeleteBlueprintNoteResponse
            The blueprint's remaining notes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.delete_blueprint_note(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            note_id="note_id",
        )
        """
        _response = self._raw_client.delete_blueprint_note(blueprint_id, note_id, request_options=request_options)
        return _response.data

    def update_blueprint_note(
        self,
        blueprint_id: BlueprintId,
        note_id: str,
        *,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintNote:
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
        BlueprintNote
            The updated note

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.update_blueprint_note(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            note_id="note_id",
            text="text",
        )
        """
        _response = self._raw_client.update_blueprint_note(
            blueprint_id, note_id, text=text, request_options=request_options
        )
        return _response.data

    def validate_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateBlueprintResponse:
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
        ValidateBlueprintResponse
            Validation job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.validate_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.validate_blueprint(blueprint_id, request_options=request_options)
        return _response.data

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
    ) -> VerifyBlueprintResponse:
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
        VerifyBlueprintResponse
            Verification job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.verify_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            source_org_id="source_org_id",
            source_blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            destination_org_id="destination_org_id",
            destination_blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.verify_blueprint(
            blueprint_id,
            source_org_id=source_org_id,
            source_blueprint_id=source_blueprint_id,
            destination_org_id=destination_org_id,
            destination_blueprint_id=destination_blueprint_id,
            source_auth_token=source_auth_token,
            destination_auth_token=destination_auth_token,
            installation_job_id=installation_job_id,
            sync_engine=sync_engine,
            request_options=request_options,
        )
        return _response.data

    def export_blueprint(
        self,
        blueprint_id: BlueprintId,
        *,
        destination_org_id: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[str] = OMIT,
        validate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportBlueprintResponse:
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
        ExportBlueprintResponse
            Blueprint export job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.export_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.export_blueprint(
            blueprint_id,
            destination_org_id=destination_org_id,
            destination_blueprint_id=destination_blueprint_id,
            validate=validate,
            request_options=request_options,
        )
        return _response.data

    def list_marketplace_slugs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListMarketplaceSlugsResponse:
        """
        List all available marketplace blueprint slugs from Webflow CMS.
        Returns cached results when available.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMarketplaceSlugsResponse
            List of marketplace slugs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.list_marketplace_slugs()
        """
        _response = self._raw_client.list_marketplace_slugs(request_options=request_options)
        return _response.data

    def publish_blueprint(
        self,
        *,
        blueprint_id: BlueprintId,
        slug: str,
        version: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishBlueprintResponse:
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
        PublishBlueprintResponse
            Blueprint publish job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.publish_blueprint(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            slug="slug",
        )
        """
        _response = self._raw_client.publish_blueprint(
            blueprint_id=blueprint_id, slug=slug, version=version, name=name, request_options=request_options
        )
        return _response.data

    def format_blueprint_description(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FormatBlueprintDescriptionResponse:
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
        FormatBlueprintDescriptionResponse
            Successfully formatted description

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.format_blueprint_description(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            text="text",
        )
        """
        _response = self._raw_client.format_blueprint_description(
            blueprint_id, text=text, request_options=request_options
        )
        return _response.data

    def suggest_blueprint_resources(
        self,
        *,
        prompt: str,
        blueprint_id: typing.Optional[BlueprintId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuggestBlueprintResourcesResponse:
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
        SuggestBlueprintResourcesResponse
            Suggested resources

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.suggest_blueprint_resources(
            prompt="everything for the hausanschluss use case",
        )
        """
        _response = self._raw_client.suggest_blueprint_resources(
            prompt=prompt, blueprint_id=blueprint_id, request_options=request_options
        )
        return _response.data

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
    ) -> AddBlueprintResourceResponse:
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
        AddBlueprintResourceResponse
            Added Blueprint Resource

        Examples
        --------
        from fern import FernApi, ResourceNodeType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.add_blueprint_resource(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            type=ResourceNodeType.DESIGNBUILDER,
        )
        """
        _response = self._raw_client.add_blueprint_resource(
            blueprint_id,
            id=id,
            type=type,
            add_dependencies=add_dependencies,
            name=name,
            address=address,
            is_root=is_root,
            is_ready=is_ready,
            is_hidden=is_hidden,
            is_disabled=is_disabled,
            hard_dependencies=hard_dependencies,
            parent_resource_ids=parent_resource_ids,
            depends_on_addresses=depends_on_addresses,
            impact_on_install=impact_on_install,
            impact_on_install_reason=impact_on_install_reason,
            request_options=request_options,
        )
        return _response.data

    def sync_dependencies(
        self,
        blueprint_id: BlueprintId,
        *,
        trigger: typing.Optional[SyncDependenciesRequestTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncDependenciesResponse:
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
        SyncDependenciesResponse
            Dependencies sync job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.sync_dependencies(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.sync_dependencies(blueprint_id, trigger=trigger, request_options=request_options)
        return _response.data

    def bulk_add_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        add_dependencies: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkAddBlueprintResourcesResponse:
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
        BulkAddBlueprintResourcesResponse
            Bulk updated Blueprint Resources

        Examples
        --------
        from fern import BlueprintResource, FernApi, ResourceNodeType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.bulk_add_blueprint_resources(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            request=[
                BlueprintResource(
                    id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                    type=ResourceNodeType.DESIGNBUILDER,
                )
            ],
        )
        """
        _response = self._raw_client.bulk_add_blueprint_resources(
            blueprint_id, request=request, add_dependencies=add_dependencies, request_options=request_options
        )
        return _response.data

    def bulk_update_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkUpdateBlueprintResourcesResponse:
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
        BulkUpdateBlueprintResourcesResponse
            Bulk updated Blueprint Resources

        Examples
        --------
        from fern import BlueprintResource, FernApi, ResourceNodeType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.bulk_update_blueprint_resources(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            request=[
                BlueprintResource(
                    id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                    type=ResourceNodeType.DESIGNBUILDER,
                )
            ],
        )
        """
        _response = self._raw_client.bulk_update_blueprint_resources(
            blueprint_id, request=request, request_options=request_options
        )
        return _response.data

    def bulk_delete_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResourceId],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkDeleteBlueprintResourcesResponse:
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
        BulkDeleteBlueprintResourcesResponse
            Bulk deleted Blueprint Resources

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.bulk_delete_blueprint_resources(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            request=["c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341"],
        )
        """
        _response = self._raw_client.bulk_delete_blueprint_resources(
            blueprint_id, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> UpdateBlueprintResourceResponse:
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
        UpdateBlueprintResourceResponse
            Updated Blueprint Resource

        Examples
        --------
        from fern import FernApi, ResourceNodeType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.update_blueprint_resource(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            resource_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            type=ResourceNodeType.DESIGNBUILDER,
        )
        """
        _response = self._raw_client.update_blueprint_resource(
            blueprint_id,
            resource_id,
            id=id,
            type=type,
            name=name,
            address=address,
            is_root=is_root,
            is_ready=is_ready,
            is_hidden=is_hidden,
            is_disabled=is_disabled,
            hard_dependencies=hard_dependencies,
            parent_resource_ids=parent_resource_ids,
            depends_on_addresses=depends_on_addresses,
            impact_on_install=impact_on_install,
            impact_on_install_reason=impact_on_install_reason,
            request_options=request_options,
        )
        return _response.data

    def delete_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        resource_id: BlueprintResourceId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteBlueprintResourceResponse:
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
        DeleteBlueprintResourceResponse
            Deleted Blueprint Resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.delete_blueprint_resource(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            resource_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.delete_blueprint_resource(
            blueprint_id, resource_id, request_options=request_options
        )
        return _response.data

    def publish_blueprint_v3(
        self,
        blueprint_id: BlueprintId,
        *,
        publish_to_marketplace: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishBlueprintV3Response:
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
        PublishBlueprintV3Response
            Blueprint export job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.publish_blueprint_v3(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.publish_blueprint_v3(
            blueprint_id, publish_to_marketplace=publish_to_marketplace, request_options=request_options
        )
        return _response.data

    def pre_install_blueprint_v3(
        self,
        *,
        blueprint_file: str,
        source_blueprint_type: typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintPreview:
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
        BlueprintPreview
            Destination-specific V3 blueprint preview

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.pre_install_blueprint_v3(
            blueprint_file="blueprint_file",
        )
        """
        _response = self._raw_client.pre_install_blueprint_v3(
            blueprint_file=blueprint_file,
            source_blueprint_type=source_blueprint_type,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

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
    ) -> InstallBlueprintV3Response:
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
        InstallBlueprintV3Response
            V3 install job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.install_blueprint_v3(
            source_org_id="source-org-id",
            source_blueprint_id="11111111-1111-1111-1111-111111111111",
            destination_org_id="source-org-id",
        )
        """
        _response = self._raw_client.install_blueprint_v3(
            destination_org_id=destination_org_id,
            source_org_id=source_org_id,
            source_blueprint_id=source_blueprint_id,
            source_blueprint_file=source_blueprint_file,
            destination_blueprint_id=destination_blueprint_id,
            destination_auth_token=destination_auth_token,
            source_blueprint_type=source_blueprint_type,
            options=options,
            slug=slug,
            auto_apply=auto_apply,
            session_credentials=session_credentials,
            request_options=request_options,
        )
        return _response.data

    def restore_blueprint_deployment_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreBlueprintDeploymentV3Response:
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
        RestoreBlueprintDeploymentV3Response
            Restore job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.restore_blueprint_deployment_v3(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.restore_blueprint_deployment_v3(
            blueprint_id, job_id, request_options=request_options
        )
        return _response.data

    def get_restore_preview(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreOutcome:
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
        RestoreOutcome
            Predicted outcome. `failed`-action items are absent here — the
            preview can't forecast errors.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.get_restore_preview(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.get_restore_preview(blueprint_id, job_id, request_options=request_options)
        return _response.data

    def trigger_deployment_health_check_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        source_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeploymentHealthReport:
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
        DeploymentHealthReport
            Health check started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.trigger_deployment_health_check_v3(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.trigger_deployment_health_check_v3(
            blueprint_id,
            job_id,
            source_org_id=source_org_id,
            source_auth_token=source_auth_token,
            request_options=request_options,
        )
        return _response.data

    def get_deployment_health_report_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeploymentHealthReport:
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
        DeploymentHealthReport
            Latest health report

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.get_deployment_health_report_v3(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.get_deployment_health_report_v3(
            blueprint_id, job_id, request_options=request_options
        )
        return _response.data

    def get_blueprint_lineage_v3(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetBlueprintLineageV3Response:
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
        GetBlueprintLineageV3Response
            Lineage entries for the blueprint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.get_blueprint_lineage_v3(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.get_blueprint_lineage_v3(blueprint_id, request_options=request_options)
        return _response.data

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
    ) -> BulkInstall:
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
        BulkInstall
            Bulk install accepted and scheduled

        Examples
        --------
        from fern import (
            BlueprintInstallationJobOptions,
            BulkInstallTargetInput,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.create_bulk_install_v3(
            source_org_id="source-org-id",
            source_blueprint_id="11111111-1111-1111-1111-111111111111",
            max_concurrency=2,
            options=BlueprintInstallationJobOptions(
                resources_to_ignore=["epilot-product_product.foo"],
            ),
            targets=[
                BulkInstallTargetInput(
                    destination_org_id="dest-org-1",
                    destination_auth_token="token-for-org-1",
                ),
                BulkInstallTargetInput(
                    destination_org_id="dest-org-2",
                    destination_blueprint_id="22222222-2222-2222-2222-222222222222",
                    destination_auth_token="token-for-org-2",
                ),
            ],
        )
        """
        _response = self._raw_client.create_bulk_install_v3(
            source_blueprint_id=source_blueprint_id,
            targets=targets,
            source_org_id=source_org_id,
            max_concurrency=max_concurrency,
            slug=slug,
            options=options,
            request_options=request_options,
        )
        return _response.data

    def get_bulk_install_v3(
        self, bulk_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BulkInstall:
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
        BulkInstall
            Bulk install parent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.get_bulk_install_v3(
            bulk_job_id="bulk_job_id",
        )
        """
        _response = self._raw_client.get_bulk_install_v3(bulk_job_id, request_options=request_options)
        return _response.data

    def list_bulk_install_targets_v3(
        self,
        bulk_job_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkInstallTargetList:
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
        BulkInstallTargetList
            A page of target rows

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.list_bulk_install_targets_v3(
            bulk_job_id="bulk_job_id",
        )
        """
        _response = self._raw_client.list_bulk_install_targets_v3(
            bulk_job_id, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def retry_bulk_install_target_v3(
        self,
        bulk_job_id: str,
        destination_org_id: str,
        *,
        destination_auth_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkInstallTarget:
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
        BulkInstallTarget
            Updated target row with hydrated latest child job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blueprints.retry_bulk_install_target_v3(
            bulk_job_id="bulk_job_id",
            destination_org_id="destination_org_id",
            destination_auth_token="destination_auth_token",
        )
        """
        _response = self._raw_client.retry_bulk_install_target_v3(
            bulk_job_id,
            destination_org_id,
            destination_auth_token=destination_auth_token,
            request_options=request_options,
        )
        return _response.data


class AsyncBlueprintsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBlueprintsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBlueprintsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBlueprintsClient
        """
        return self._raw_client

    async def list_blueprints(
        self, *, archived: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ListBlueprintsResponse:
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
        ListBlueprintsResponse
            Blueprints

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.list_blueprints()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_blueprints(archived=archived, request_options=request_options)
        return _response.data

    async def create_blueprint(
        self, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
        """
        Create a Blueprint

        Parameters
        ----------
        request : Blueprint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blueprint
            Created Blueprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomBlueprint, CustomBlueprintSourceType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.create_blueprint(
                request=CustomBlueprint(
                    title="title",
                    source_type=CustomBlueprintSourceType.CUSTOM,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_blueprint(request=request, request_options=request_options)
        return _response.data

    async def list_installed_marketplace_blueprints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListInstalledMarketplaceBlueprintsResponse:
        """
        List installed Marketplace Blueprints for the organization.
        When multiple blueprints have the same slug, returns only the most recently created one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListInstalledMarketplaceBlueprintsResponse
            Installed Marketplace Blueprints

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.list_installed_marketplace_blueprints()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_installed_marketplace_blueprints(request_options=request_options)
        return _response.data

    async def pre_install_blueprint(
        self,
        *,
        blueprint_file: typing.Optional[str] = OMIT,
        source_blueprint_type: typing.Optional[PreInstallBlueprintRequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintPreview:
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
        BlueprintPreview
            Blueprint preview data for UI display

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.pre_install_blueprint()


        asyncio.run(main())
        """
        _response = await self._raw_client.pre_install_blueprint(
            blueprint_file=blueprint_file,
            source_blueprint_type=source_blueprint_type,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

    async def get_blueprint_preview(
        self, preview_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintPreview:
        """
        Get Blueprint Preview by ID

        Parameters
        ----------
        preview_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintPreview
            Blueprint Preview

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.get_blueprint_preview(
                preview_id="preview_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_blueprint_preview(preview_id, request_options=request_options)
        return _response.data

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
    ) -> InstallBlueprintResponse:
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
        InstallBlueprintResponse
            Blueprint installation job started

        Examples
        --------
        import asyncio

        from fern.blueprints import InstallBlueprintRequestMode

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.install_blueprint(
                mode=InstallBlueprintRequestMode.SIMPLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.install_blueprint(
            mode=mode,
            source_org_id=source_org_id,
            source_blueprint_id=source_blueprint_id,
            source_blueprint_file=source_blueprint_file,
            destination_org_id=destination_org_id,
            destination_blueprint_id=destination_blueprint_id,
            source_auth_token=source_auth_token,
            destination_auth_token=destination_auth_token,
            options=options,
            source_blueprint_type=source_blueprint_type,
            slug=slug,
            auto_enable_features=auto_enable_features,
            request_options=request_options,
        )
        return _response.data

    async def get_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
        """
        Get Blueprint by ID

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blueprint
            Blueprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.get_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_blueprint(blueprint_id, request_options=request_options)
        return _response.data

    async def update_blueprint(
        self, blueprint_id: BlueprintId, *, request: Blueprint, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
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
        Blueprint
            Updated Blueprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomBlueprint, CustomBlueprintSourceType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.update_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                request=CustomBlueprint(
                    title="title",
                    source_type=CustomBlueprintSourceType.CUSTOM,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_blueprint(
            blueprint_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Blueprint:
        """
        Delete a Blueprint

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blueprint
            Deleted Blueprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.delete_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_blueprint(blueprint_id, request_options=request_options)
        return _response.data

    async def add_blueprint_note(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintNote:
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
        BlueprintNote
            The created note

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.add_blueprint_note(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_blueprint_note(blueprint_id, text=text, request_options=request_options)
        return _response.data

    async def delete_blueprint_note(
        self, blueprint_id: BlueprintId, note_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteBlueprintNoteResponse:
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
        DeleteBlueprintNoteResponse
            The blueprint's remaining notes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.delete_blueprint_note(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                note_id="note_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_blueprint_note(blueprint_id, note_id, request_options=request_options)
        return _response.data

    async def update_blueprint_note(
        self,
        blueprint_id: BlueprintId,
        note_id: str,
        *,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintNote:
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
        BlueprintNote
            The updated note

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.update_blueprint_note(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                note_id="note_id",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_blueprint_note(
            blueprint_id, note_id, text=text, request_options=request_options
        )
        return _response.data

    async def validate_blueprint(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateBlueprintResponse:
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
        ValidateBlueprintResponse
            Validation job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.validate_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_blueprint(blueprint_id, request_options=request_options)
        return _response.data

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
    ) -> VerifyBlueprintResponse:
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
        VerifyBlueprintResponse
            Verification job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.verify_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                source_org_id="source_org_id",
                source_blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                destination_org_id="destination_org_id",
                destination_blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_blueprint(
            blueprint_id,
            source_org_id=source_org_id,
            source_blueprint_id=source_blueprint_id,
            destination_org_id=destination_org_id,
            destination_blueprint_id=destination_blueprint_id,
            source_auth_token=source_auth_token,
            destination_auth_token=destination_auth_token,
            installation_job_id=installation_job_id,
            sync_engine=sync_engine,
            request_options=request_options,
        )
        return _response.data

    async def export_blueprint(
        self,
        blueprint_id: BlueprintId,
        *,
        destination_org_id: typing.Optional[str] = OMIT,
        destination_blueprint_id: typing.Optional[str] = OMIT,
        validate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportBlueprintResponse:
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
        ExportBlueprintResponse
            Blueprint export job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.export_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_blueprint(
            blueprint_id,
            destination_org_id=destination_org_id,
            destination_blueprint_id=destination_blueprint_id,
            validate=validate,
            request_options=request_options,
        )
        return _response.data

    async def list_marketplace_slugs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListMarketplaceSlugsResponse:
        """
        List all available marketplace blueprint slugs from Webflow CMS.
        Returns cached results when available.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMarketplaceSlugsResponse
            List of marketplace slugs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.list_marketplace_slugs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_marketplace_slugs(request_options=request_options)
        return _response.data

    async def publish_blueprint(
        self,
        *,
        blueprint_id: BlueprintId,
        slug: str,
        version: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishBlueprintResponse:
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
        PublishBlueprintResponse
            Blueprint publish job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.publish_blueprint(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_blueprint(
            blueprint_id=blueprint_id, slug=slug, version=version, name=name, request_options=request_options
        )
        return _response.data

    async def format_blueprint_description(
        self, blueprint_id: BlueprintId, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FormatBlueprintDescriptionResponse:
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
        FormatBlueprintDescriptionResponse
            Successfully formatted description

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.format_blueprint_description(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.format_blueprint_description(
            blueprint_id, text=text, request_options=request_options
        )
        return _response.data

    async def suggest_blueprint_resources(
        self,
        *,
        prompt: str,
        blueprint_id: typing.Optional[BlueprintId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuggestBlueprintResourcesResponse:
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
        SuggestBlueprintResourcesResponse
            Suggested resources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.suggest_blueprint_resources(
                prompt="everything for the hausanschluss use case",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.suggest_blueprint_resources(
            prompt=prompt, blueprint_id=blueprint_id, request_options=request_options
        )
        return _response.data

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
    ) -> AddBlueprintResourceResponse:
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
        AddBlueprintResourceResponse
            Added Blueprint Resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ResourceNodeType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.add_blueprint_resource(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                type=ResourceNodeType.DESIGNBUILDER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_blueprint_resource(
            blueprint_id,
            id=id,
            type=type,
            add_dependencies=add_dependencies,
            name=name,
            address=address,
            is_root=is_root,
            is_ready=is_ready,
            is_hidden=is_hidden,
            is_disabled=is_disabled,
            hard_dependencies=hard_dependencies,
            parent_resource_ids=parent_resource_ids,
            depends_on_addresses=depends_on_addresses,
            impact_on_install=impact_on_install,
            impact_on_install_reason=impact_on_install_reason,
            request_options=request_options,
        )
        return _response.data

    async def sync_dependencies(
        self,
        blueprint_id: BlueprintId,
        *,
        trigger: typing.Optional[SyncDependenciesRequestTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncDependenciesResponse:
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
        SyncDependenciesResponse
            Dependencies sync job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.sync_dependencies(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_dependencies(
            blueprint_id, trigger=trigger, request_options=request_options
        )
        return _response.data

    async def bulk_add_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        add_dependencies: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkAddBlueprintResourcesResponse:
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
        BulkAddBlueprintResourcesResponse
            Bulk updated Blueprint Resources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BlueprintResource, ResourceNodeType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.bulk_add_blueprint_resources(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                request=[
                    BlueprintResource(
                        id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                        type=ResourceNodeType.DESIGNBUILDER,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_add_blueprint_resources(
            blueprint_id, request=request, add_dependencies=add_dependencies, request_options=request_options
        )
        return _response.data

    async def bulk_update_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResource],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkUpdateBlueprintResourcesResponse:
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
        BulkUpdateBlueprintResourcesResponse
            Bulk updated Blueprint Resources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BlueprintResource, ResourceNodeType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.bulk_update_blueprint_resources(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                request=[
                    BlueprintResource(
                        id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                        type=ResourceNodeType.DESIGNBUILDER,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_update_blueprint_resources(
            blueprint_id, request=request, request_options=request_options
        )
        return _response.data

    async def bulk_delete_blueprint_resources(
        self,
        blueprint_id: BlueprintId,
        *,
        request: typing.Sequence[BlueprintResourceId],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkDeleteBlueprintResourcesResponse:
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
        BulkDeleteBlueprintResourcesResponse
            Bulk deleted Blueprint Resources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.bulk_delete_blueprint_resources(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                request=["c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_delete_blueprint_resources(
            blueprint_id, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> UpdateBlueprintResourceResponse:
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
        UpdateBlueprintResourceResponse
            Updated Blueprint Resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ResourceNodeType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.update_blueprint_resource(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                resource_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                type=ResourceNodeType.DESIGNBUILDER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_blueprint_resource(
            blueprint_id,
            resource_id,
            id=id,
            type=type,
            name=name,
            address=address,
            is_root=is_root,
            is_ready=is_ready,
            is_hidden=is_hidden,
            is_disabled=is_disabled,
            hard_dependencies=hard_dependencies,
            parent_resource_ids=parent_resource_ids,
            depends_on_addresses=depends_on_addresses,
            impact_on_install=impact_on_install,
            impact_on_install_reason=impact_on_install_reason,
            request_options=request_options,
        )
        return _response.data

    async def delete_blueprint_resource(
        self,
        blueprint_id: BlueprintId,
        resource_id: BlueprintResourceId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteBlueprintResourceResponse:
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
        DeleteBlueprintResourceResponse
            Deleted Blueprint Resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.delete_blueprint_resource(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                resource_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_blueprint_resource(
            blueprint_id, resource_id, request_options=request_options
        )
        return _response.data

    async def publish_blueprint_v3(
        self,
        blueprint_id: BlueprintId,
        *,
        publish_to_marketplace: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishBlueprintV3Response:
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
        PublishBlueprintV3Response
            Blueprint export job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.publish_blueprint_v3(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_blueprint_v3(
            blueprint_id, publish_to_marketplace=publish_to_marketplace, request_options=request_options
        )
        return _response.data

    async def pre_install_blueprint_v3(
        self,
        *,
        blueprint_file: str,
        source_blueprint_type: typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintPreview:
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
        BlueprintPreview
            Destination-specific V3 blueprint preview

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.pre_install_blueprint_v3(
                blueprint_file="blueprint_file",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pre_install_blueprint_v3(
            blueprint_file=blueprint_file,
            source_blueprint_type=source_blueprint_type,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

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
    ) -> InstallBlueprintV3Response:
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
        InstallBlueprintV3Response
            V3 install job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.install_blueprint_v3(
                source_org_id="source-org-id",
                source_blueprint_id="11111111-1111-1111-1111-111111111111",
                destination_org_id="source-org-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.install_blueprint_v3(
            destination_org_id=destination_org_id,
            source_org_id=source_org_id,
            source_blueprint_id=source_blueprint_id,
            source_blueprint_file=source_blueprint_file,
            destination_blueprint_id=destination_blueprint_id,
            destination_auth_token=destination_auth_token,
            source_blueprint_type=source_blueprint_type,
            options=options,
            slug=slug,
            auto_apply=auto_apply,
            session_credentials=session_credentials,
            request_options=request_options,
        )
        return _response.data

    async def restore_blueprint_deployment_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreBlueprintDeploymentV3Response:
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
        RestoreBlueprintDeploymentV3Response
            Restore job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.restore_blueprint_deployment_v3(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_blueprint_deployment_v3(
            blueprint_id, job_id, request_options=request_options
        )
        return _response.data

    async def get_restore_preview(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreOutcome:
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
        RestoreOutcome
            Predicted outcome. `failed`-action items are absent here — the
            preview can't forecast errors.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.get_restore_preview(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_restore_preview(blueprint_id, job_id, request_options=request_options)
        return _response.data

    async def trigger_deployment_health_check_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        source_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeploymentHealthReport:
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
        DeploymentHealthReport
            Health check started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.trigger_deployment_health_check_v3(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_deployment_health_check_v3(
            blueprint_id,
            job_id,
            source_org_id=source_org_id,
            source_auth_token=source_auth_token,
            request_options=request_options,
        )
        return _response.data

    async def get_deployment_health_report_v3(
        self,
        blueprint_id: BlueprintId,
        job_id: BlueprintJobId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeploymentHealthReport:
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
        DeploymentHealthReport
            Latest health report

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.get_deployment_health_report_v3(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_deployment_health_report_v3(
            blueprint_id, job_id, request_options=request_options
        )
        return _response.data

    async def get_blueprint_lineage_v3(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetBlueprintLineageV3Response:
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
        GetBlueprintLineageV3Response
            Lineage entries for the blueprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.get_blueprint_lineage_v3(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_blueprint_lineage_v3(blueprint_id, request_options=request_options)
        return _response.data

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
    ) -> BulkInstall:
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
        BulkInstall
            Bulk install accepted and scheduled

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            BlueprintInstallationJobOptions,
            BulkInstallTargetInput,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.create_bulk_install_v3(
                source_org_id="source-org-id",
                source_blueprint_id="11111111-1111-1111-1111-111111111111",
                max_concurrency=2,
                options=BlueprintInstallationJobOptions(
                    resources_to_ignore=["epilot-product_product.foo"],
                ),
                targets=[
                    BulkInstallTargetInput(
                        destination_org_id="dest-org-1",
                        destination_auth_token="token-for-org-1",
                    ),
                    BulkInstallTargetInput(
                        destination_org_id="dest-org-2",
                        destination_blueprint_id="22222222-2222-2222-2222-222222222222",
                        destination_auth_token="token-for-org-2",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bulk_install_v3(
            source_blueprint_id=source_blueprint_id,
            targets=targets,
            source_org_id=source_org_id,
            max_concurrency=max_concurrency,
            slug=slug,
            options=options,
            request_options=request_options,
        )
        return _response.data

    async def get_bulk_install_v3(
        self, bulk_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BulkInstall:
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
        BulkInstall
            Bulk install parent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.get_bulk_install_v3(
                bulk_job_id="bulk_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bulk_install_v3(bulk_job_id, request_options=request_options)
        return _response.data

    async def list_bulk_install_targets_v3(
        self,
        bulk_job_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkInstallTargetList:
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
        BulkInstallTargetList
            A page of target rows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.list_bulk_install_targets_v3(
                bulk_job_id="bulk_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bulk_install_targets_v3(
            bulk_job_id, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def retry_bulk_install_target_v3(
        self,
        bulk_job_id: str,
        destination_org_id: str,
        *,
        destination_auth_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkInstallTarget:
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
        BulkInstallTarget
            Updated target row with hydrated latest child job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blueprints.retry_bulk_install_target_v3(
                bulk_job_id="bulk_job_id",
                destination_org_id="destination_org_id",
                destination_auth_token="destination_auth_token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_bulk_install_target_v3(
            bulk_job_id,
            destination_org_id,
            destination_auth_token=destination_auth_token,
            request_options=request_options,
        )
        return _response.data
