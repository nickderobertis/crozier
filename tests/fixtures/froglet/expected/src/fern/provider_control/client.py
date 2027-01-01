

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.locked_python_bundle_envelope_v1 import LockedPythonBundleEnvelopeV1
from ..types.managed_publication_bundle import ManagedPublicationBundle
from ..types.managed_publication_capsule import ManagedPublicationCapsule
from ..types.managed_publication_operation_record import ManagedPublicationOperationRecord
from ..types.managed_publication_package import ManagedPublicationPackage
from ..types.managed_publication_plan import ManagedPublicationPlan
from ..types.provider_control_mutation_response import ProviderControlMutationResponse
from ..types.provider_publication_mutation_response import ProviderPublicationMutationResponse
from ..types.provider_publication_operations_response import ProviderPublicationOperationsResponse
from ..types.provider_publication_response import ProviderPublicationResponse
from ..types.provider_publication_revision_response import ProviderPublicationRevisionResponse
from ..types.provider_publication_revisions_response import ProviderPublicationRevisionsResponse
from ..types.provider_publications_response import ProviderPublicationsResponse
from ..types.publication_build_evidence_v1 import PublicationBuildEvidenceV1
from ..types.publication_currency import PublicationCurrency
from ..types.publication_data_source import PublicationDataSource
from ..types.publication_limits import PublicationLimits
from ..types.publication_mount import PublicationMount
from ..types.publication_settlement import PublicationSettlement
from ..types.relay_transport_activation_response import RelayTransportActivationResponse
from ..types.relay_transport_deactivation_response import RelayTransportDeactivationResponse
from ..types.signed_publication_canary_result_v1 import SignedPublicationCanaryResultV1
from ..types.verification_fixture import VerificationFixture
from .raw_client import AsyncRawProviderControlClient, RawProviderControlClient
from .types.managed_publication_registration_status import ManagedPublicationRegistrationStatus
from .types.provider_control_publish_artifact_request_mode import ProviderControlPublishArtifactRequestMode
from .types.provider_control_publish_artifact_request_publication_state import (
    ProviderControlPublishArtifactRequestPublicationState,
)
from .types.provider_control_publish_artifact_request_schema_version import (
    ProviderControlPublishArtifactRequestSchemaVersion,
)
from .types.provider_safeguard_status_response import ProviderSafeguardStatusResponse
from .types.publication_canary_request_v1schema_version import PublicationCanaryRequestV1SchemaVersion


OMIT = typing.cast(typing.Any, ...)


class ProviderControlClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProviderControlClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProviderControlClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProviderControlClient
        """
        return self._raw_client

    def list_provider_invitations(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.list_provider_invitations()
        """
        _response = self._raw_client.list_provider_invitations(request_options=request_options)
        return _response.data

    def issue_provider_invitation(
        self, *, name: str, expires_at: int, max_requests: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Returns a random access_token once with Cache-Control no-store; only its SHA-256 hash is stored. Clients send X-Froglet-Access-Token on quote and deal creation over HTTPS. A normal invocation consumes two requests; refused or failed requests also count. This is provider-wide access, not a per-service grant or operator authority. It does not bypass the provider's persistent global allowances. Credentials never belong in URLs.

        Parameters
        ----------
        name : str

        expires_at : int
            Unix seconds; future expiry within 30 days.

        max_requests : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.issue_provider_invitation(
            name="name",
            expires_at=1,
            max_requests=1,
        )
        """
        _response = self._raw_client.issue_provider_invitation(
            name=name, expires_at=expires_at, max_requests=max_requests, request_options=request_options
        )
        return _response.data

    def revoke_provider_invitation(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.revoke_provider_invitation(
            id="id",
        )
        """
        _response = self._raw_client.revoke_provider_invitation(id, request_options=request_options)
        return _response.data

    def provider_safeguard_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderSafeguardStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderSafeguardStatusResponse
            Effective access policy, durable usage and pause, storage checks, active deals, and process-lifetime quota decisions. Runtime reservations are not cloud currency.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.provider_safeguard_status()
        """
        _response = self._raw_client.provider_safeguard_status(request_options=request_options)
        return _response.data

    def update_provider_pause(
        self,
        *,
        paused: bool,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        paused : bool

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.update_provider_pause(
            paused=True,
        )
        """
        _response = self._raw_client.update_provider_pause(
            paused=paused, reason=reason, request_options=request_options
        )
        return _response.data

    def prune_provider_disposable_cache(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.prune_provider_disposable_cache()
        """
        _response = self._raw_client.prune_provider_disposable_cache(request_options=request_options)
        return _response.data

    def publish_provider_artifact(
        self,
        *,
        service_id: str,
        price_sats: int,
        schema_version: typing.Optional[ProviderControlPublishArtifactRequestSchemaVersion] = OMIT,
        offer_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        artifact_path: typing.Optional[str] = OMIT,
        wasm_module_hex: typing.Optional[str] = OMIT,
        inline_source: typing.Optional[str] = OMIT,
        python_bundle: typing.Optional[LockedPythonBundleEnvelopeV1] = OMIT,
        source_kind: typing.Optional[str] = OMIT,
        oci_reference: typing.Optional[str] = OMIT,
        oci_digest: typing.Optional[str] = OMIT,
        runtime: typing.Optional[str] = OMIT,
        package_kind: typing.Optional[str] = OMIT,
        entrypoint_kind: typing.Optional[str] = OMIT,
        entrypoint: typing.Optional[str] = OMIT,
        contract_version: typing.Optional[str] = OMIT,
        mounts: typing.Optional[typing.Sequence[PublicationMount]] = OMIT,
        capabilities: typing.Optional[typing.Sequence[str]] = OMIT,
        data_source: typing.Optional[PublicationDataSource] = OMIT,
        build_evidence: typing.Optional[PublicationBuildEvidenceV1] = OMIT,
        summary: typing.Optional[str] = OMIT,
        starter: typing.Optional[str] = OMIT,
        mode: typing.Optional[ProviderControlPublishArtifactRequestMode] = OMIT,
        base_fee_msat: typing.Optional[int] = OMIT,
        success_fee_msat: typing.Optional[int] = OMIT,
        settlement_method: typing.Optional[PublicationSettlement] = OMIT,
        price_currency: typing.Optional[PublicationCurrency] = OMIT,
        limits: typing.Optional[PublicationLimits] = OMIT,
        publication_state: typing.Optional[ProviderControlPublishArtifactRequestPublicationState] = OMIT,
        input_schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        output_schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        verification: typing.Optional[VerificationFixture] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderControlMutationResponse:
        """
        Provider-control endpoint for publishing a locally built artifact as a named service through `froglet.publication-intent.v1`. When a private verification fixture is supplied, the provider executes it locally before persistence and returns `LocalVerificationEvidence` plus a `froglet.publication-revision.v1` signed statement. These are application-layer publication records, not Kernel artifacts. `starter`, `input_schema`, and `output_schema` are client guidance metadata and do not replace handler-side validation.

        Parameters
        ----------
        service_id : str
            Named service identifier to expose in the provider catalog.

        price_sats : int
            Legacy whole-unit success amount. When `success_fee_msat` is also supplied it must equal `price_sats * 1000`.

        schema_version : typing.Optional[ProviderControlPublishArtifactRequestSchemaVersion]
            Required for current authoring adapters; legacy direct clients may omit it.

        offer_id : typing.Optional[str]
            Optional offer id; defaults to `service_id`.

        project_id : typing.Optional[str]
            Optional project identifier retained in provider metadata.

        artifact_path : typing.Optional[str]
            Local artifact path for Wasm modules or Python source.

        wasm_module_hex : typing.Optional[str]
            Inline Wasm module bytes encoded as hex.

        inline_source : typing.Optional[str]
            Compatibility-only raw Python source for `runtime=python package_kind=inline_source`. Current authoring adapters submit `python_bundle` instead.

        python_bundle : typing.Optional[LockedPythonBundleEnvelopeV1]
            Current provider-private locked Python package. It is mutually exclusive with raw `inline_source`, data, Wasm, and OCI source fields and requires matching `build_evidence`.

        source_kind : typing.Optional[str]
            Optional informational source classification retained by the provider.

        oci_reference : typing.Optional[str]
            OCI image reference for `package_kind=oci_image`.

        oci_digest : typing.Optional[str]
            Digest pin for the OCI image.

        runtime : typing.Optional[str]
            Runtime hint, for example `wasm`, `python`, or `container`.

        package_kind : typing.Optional[str]
            Package kind, for example `inline_module`, `inline_source`, or `oci_image`.

        entrypoint_kind : typing.Optional[str]
            Entrypoint kind, for example `handler`, `script`, `module`, or `builtin`.

        entrypoint : typing.Optional[str]
            Entrypoint path or identifier.

        contract_version : typing.Optional[str]
            Execution contract version for the service.

        mounts : typing.Optional[typing.Sequence[PublicationMount]]
            Authoring mount handles must be unique within the intent.

        capabilities : typing.Optional[typing.Sequence[str]]
            Provider-required capability strings such as `compute.gpu`.

        data_source : typing.Optional[PublicationDataSource]
            Typed native read-only data snapshot; mutually exclusive with executable artifact fields. CSV package identity binds both bytes and the explicit schema.

        build_evidence : typing.Optional[PublicationBuildEvidenceV1]
            Local builder evidence validated against the resulting package binding.

        summary : typing.Optional[str]
            Human-readable service summary.

        starter : typing.Optional[str]
            Compact JSON example input for LLM/client guidance; not stronger than `input_schema`.

        mode : typing.Optional[ProviderControlPublishArtifactRequestMode]

        base_fee_msat : typing.Optional[int]
            Raw base leg bound into the signed offer. Divide by 1000 for the currency minor-unit amount shown in a Publication Revision.

        success_fee_msat : typing.Optional[int]
            Raw success leg bound into the signed offer. Divide by 1000 for the currency minor-unit amount shown in a Publication Revision.

        settlement_method : typing.Optional[PublicationSettlement]

        price_currency : typing.Optional[PublicationCurrency]

        limits : typing.Optional[PublicationLimits]

        publication_state : typing.Optional[ProviderControlPublishArtifactRequestPublicationState]

        input_schema : typing.Optional[typing.Dict[str, typing.Any]]

        output_schema : typing.Optional[typing.Dict[str, typing.Any]]

        verification : typing.Optional[VerificationFixture]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderControlMutationResponse
            Published offer metadata and signed artifact references. Local verification and publication revision evidence are present only when a verification fixture ran successfully.

        Examples
        --------
        from fern.provider_control import (
            ProviderControlPublishArtifactRequestMode,
            ProviderControlPublishArtifactRequestSchemaVersion,
        )

        from fern import (
            FernApi,
            PublicationCurrency,
            PublicationLimits,
            PublicationSettlement,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.publish_provider_artifact(
            schema_version=ProviderControlPublishArtifactRequestSchemaVersion.FROGLET_PUBLICATION_INTENT_V1,
            service_id="echo-json",
            inline_source="def handler(event, context):\n    return event\n",
            runtime="python",
            package_kind="inline_source",
            entrypoint_kind="handler",
            entrypoint="handler",
            contract_version="froglet.python.handler_json.v1",
            capabilities=["capabilities"],
            mode=ProviderControlPublishArtifactRequestMode.SYNC,
            price_sats=0,
            settlement_method=PublicationSettlement.NONE,
            price_currency=PublicationCurrency.SAT,
            limits=PublicationLimits(
                max_input_bytes=16384,
                max_runtime_ms=5000,
                max_memory_bytes=16777216,
                max_output_bytes=16384,
                fuel_limit=0,
            ),
            verification={
                "input": {"message": "hello"},
                "expected_output": {"message": "hello"},
            },
        )
        """
        _response = self._raw_client.publish_provider_artifact(
            service_id=service_id,
            price_sats=price_sats,
            schema_version=schema_version,
            offer_id=offer_id,
            project_id=project_id,
            artifact_path=artifact_path,
            wasm_module_hex=wasm_module_hex,
            inline_source=inline_source,
            python_bundle=python_bundle,
            source_kind=source_kind,
            oci_reference=oci_reference,
            oci_digest=oci_digest,
            runtime=runtime,
            package_kind=package_kind,
            entrypoint_kind=entrypoint_kind,
            entrypoint=entrypoint,
            contract_version=contract_version,
            mounts=mounts,
            capabilities=capabilities,
            data_source=data_source,
            build_evidence=build_evidence,
            summary=summary,
            starter=starter,
            mode=mode,
            base_fee_msat=base_fee_msat,
            success_fee_msat=success_fee_msat,
            settlement_method=settlement_method,
            price_currency=price_currency,
            limits=limits,
            publication_state=publication_state,
            input_schema=input_schema,
            output_schema=output_schema,
            verification=verification,
            request_options=request_options,
        )
        return _response.data

    def get_managed_publication_package_request(
        self,
        *,
        bundle: ManagedPublicationBundle,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Read-only target/profile lookup returning the canonical package request and digest-verified base OCI manifest/config bytes.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        target : str

        profile : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Exact package request plus base manifest/config base64.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.get_managed_publication_package_request(
            bundle={"key": "value"},
            target="target",
            profile="profile",
        )
        """
        _response = self._raw_client.get_managed_publication_package_request(
            bundle=bundle, target=target, profile=profile, request_options=request_options
        )
        return _response.data

    def plan_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        package: ManagedPublicationPackage,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationPlan:
        """
        Read-only external-operator planning; no registry, host, DNS, or cloud mutation is allowed.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        package : ManagedPublicationPackage

        target : str

        profile : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationPlan
            Exact approval-bound plan.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.plan_managed_publication(
            bundle={"key": "value"},
            package={"key": "value"},
            target="target",
            profile="profile",
        )
        """
        _response = self._raw_client.plan_managed_publication(
            bundle=bundle, package=package, target=target, profile=profile, request_options=request_options
        )
        return _response.data

    def upload_managed_publication_image(
        self,
        *,
        plan: ManagedPublicationPlan,
        layout: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        plan : ManagedPublicationPlan

        layout : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Registry exposes the exact digest-addressed manifest.

        Examples
        --------
        from fern import FernApi, ManagedPublicationPlan

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.upload_managed_publication_image(
            plan=ManagedPublicationPlan(
                plan_hash="plan_hash",
                payload={"key": "value"},
            ),
            layout={"key": "value"},
        )
        """
        _response = self._raw_client.upload_managed_publication_image(
            plan=plan, layout=layout, request_options=request_options
        )
        return _response.data

    def prepare_managed_publication_durably(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationOperationRecord:
        """
        Idempotent compare-and-match gate required before registry upload; a different plan or consent conflicts.

        Parameters
        ----------
        plan : ManagedPublicationPlan

        consent_hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Exact plan and consent are durable; an existing matching operation returns its current phase for idempotent resume.

        Examples
        --------
        from fern import FernApi, ManagedPublicationPlan

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.prepare_managed_publication_durably(
            plan=ManagedPublicationPlan(
                plan_hash="plan_hash",
                payload={"key": "value"},
            ),
            consent_hash="consent_hash",
        )
        """
        _response = self._raw_client.prepare_managed_publication_durably(
            plan=plan, consent_hash=consent_hash, request_options=request_options
        )
        return _response.data

    def build_managed_publication_capsule(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        revision_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationCapsule:
        """
        Read-only derivation of an endpoint-specific Descriptor/Offer/Revision from one exact locally verified source revision.

        Parameters
        ----------
        plan : ManagedPublicationPlan

        consent_hash : str

        revision_hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationCapsule
            Self-contained exact managed capsule.

        Examples
        --------
        from fern import FernApi, ManagedPublicationPlan

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.build_managed_publication_capsule(
            plan=ManagedPublicationPlan(
                plan_hash="plan_hash",
                payload={"key": "value"},
            ),
            consent_hash="consent_hash",
            revision_hash="revision_hash",
        )
        """
        _response = self._raw_client.build_managed_publication_capsule(
            plan=plan, consent_hash=consent_hash, revision_hash=revision_hash, request_options=request_options
        )
        return _response.data

    def import_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Managed-runner endpoint. It verifies paired identity, target configuration, private local fixture, Descriptor/Offer binding, and byte-identical Revision before atomic persistence.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        capsule : ManagedPublicationCapsule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Exact managed Revision is active on this node.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.import_managed_publication(
            bundle={"key": "value"},
            capsule={"key": "value"},
        )
        """
        _response = self._raw_client.import_managed_publication(
            bundle=bundle, capsule=capsule, request_options=request_options
        )
        return _response.data

    def activate_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationOperationRecord:
        """
        Records every external phase before mutation, executes only exact approval hashes, and invokes pre-approved compensation on failure.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        capsule : ManagedPublicationCapsule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Deployment reached exact remote-canary verification.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.activate_managed_publication(
            bundle={"key": "value"},
            capsule={"key": "value"},
        )
        """
        _response = self._raw_client.activate_managed_publication(
            bundle=bundle, capsule=capsule, request_options=request_options
        )
        return _response.data

    def get_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Validated durable operation record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.get_managed_publication_operation(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.get_managed_publication_operation(operation_id, request_options=request_options)
        return _response.data

    def reconcile_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Uses read-only adapter status; unknown outcomes are not blindly replayed.

        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Reconciled to a proven canary-verified or compensated state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.reconcile_managed_publication_operation(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.reconcile_managed_publication_operation(
            operation_id, request_options=request_options
        )
        return _response.data

    def compensate_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Compensation is durably proven or was already complete.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.compensate_managed_publication_operation(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.compensate_managed_publication_operation(
            operation_id, request_options=request_options
        )
        return _response.data

    def begin_managed_publication_registration(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Registration phase is durable and idempotent.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.begin_managed_publication_registration(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.begin_managed_publication_registration(
            operation_id, request_options=request_options
        )
        return _response.data

    def complete_managed_publication_registration(
        self,
        operation_id: str,
        *,
        marketplace_url: str,
        status: ManagedPublicationRegistrationStatus,
        provider_id: str,
        validated_offer_hash: str,
        validated_revision_hash: str,
        registered_at_epoch_seconds: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        marketplace_url : str

        status : ManagedPublicationRegistrationStatus

        provider_id : str

        validated_offer_hash : str

        validated_revision_hash : str

        registered_at_epoch_seconds : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Operation is active with exact normalized registration evidence.

        Examples
        --------
        from fern.provider_control import ManagedPublicationRegistrationStatus

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.complete_managed_publication_registration(
            operation_id="operation_id",
            marketplace_url="marketplace_url",
            status=ManagedPublicationRegistrationStatus.ACTIVE,
            provider_id="provider_id",
            validated_offer_hash="validated_offer_hash",
            validated_revision_hash="validated_revision_hash",
            registered_at_epoch_seconds=1000000,
        )
        """
        _response = self._raw_client.complete_managed_publication_registration(
            operation_id,
            marketplace_url=marketplace_url,
            status=status,
            provider_id=provider_id,
            validated_offer_hash=validated_offer_hash,
            validated_revision_hash=validated_revision_hash,
            registered_at_epoch_seconds=registered_at_epoch_seconds,
            request_options=request_options,
        )
        return _response.data

    def activate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RelayTransportActivationResponse:
        """
        Atomically validates and persists the exact service, revision, activation token, approval-bound public URL, and exact relay control endpoint, then opens or shares the relay tunnel and waits for that exact endpoint to report `up`. Repeating the same request is idempotent. Configuration alone never calls this endpoint and never opens forwarding.

        Parameters
        ----------
        service_id : str

        revision_hash : str

        activation_token : str

        public_url : str

        relay_control_url : str
            Exact configured relay control endpoint approved by the caller; non-TLS WS is accepted only for literal loopback development endpoints.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RelayTransportActivationResponse
            Exact grant is durable and the endpoint is live.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.activate_exact_relay_transport_grant(
            service_id="service_id",
            revision_hash="revision_hash",
            activation_token="activation_token",
            public_url="public_url",
            relay_control_url="relay_control_url",
        )
        """
        _response = self._raw_client.activate_exact_relay_transport_grant(
            service_id=service_id,
            revision_hash=revision_hash,
            activation_token=activation_token,
            public_url=public_url,
            relay_control_url=relay_control_url,
            request_options=request_options,
        )
        return _response.data

    def deactivate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RelayTransportDeactivationResponse:
        """
        Compare-and-delete withdrawal for one exact activation. The shared tunnel stays online while any other exact publication grant remains.

        Parameters
        ----------
        service_id : str

        revision_hash : str

        activation_token : str

        public_url : str

        relay_control_url : str
            Exact configured relay control endpoint approved by the caller; non-TLS WS is accepted only for literal loopback development endpoints.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RelayTransportDeactivationResponse
            Grant is absent after this idempotent request.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.deactivate_exact_relay_transport_grant(
            service_id="service_id",
            revision_hash="revision_hash",
            activation_token="activation_token",
            public_url="public_url",
            relay_control_url="relay_control_url",
        )
        """
        _response = self._raw_client.deactivate_exact_relay_transport_grant(
            service_id=service_id,
            revision_hash=revision_hash,
            activation_token=activation_token,
            public_url=public_url,
            relay_control_url=relay_control_url,
            request_options=request_options,
        )
        return _response.data

    def list_provider_publications(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationsResponse:
        """
        Returns the provider-local activation state for services that have a verified immutable Publication Revision. Legacy offers without such a revision are not synthesized into this list.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationsResponse
            Bounded lifecycle list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.list_provider_publications()
        """
        _response = self._raw_client.list_provider_publications(limit=limit, request_options=request_options)
        return _response.data

    def get_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationResponse:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationResponse
            Exact service lifecycle.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.get_provider_publication(
            service_id="service_id",
        )
        """
        _response = self._raw_client.get_provider_publication(service_id, request_options=request_options)
        return _response.data

    def list_provider_publication_revisions(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderPublicationRevisionsResponse:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationRevisionsResponse
            Newest-first bounded immutable revision history.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.list_provider_publication_revisions(
            service_id="service_id",
        )
        """
        _response = self._raw_client.list_provider_publication_revisions(
            service_id, limit=limit, request_options=request_options
        )
        return _response.data

    def get_provider_publication_revision(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationRevisionResponse:
        """
        Loads the exact revision, verifies its signature and stored metadata, and fails with 500 rather than returning corrupt local state.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        revision_hash : str
            Exact immutable Publication Revision hash.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationRevisionResponse
            Verified stored revision.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.get_provider_publication_revision(
            service_id="service_id",
            revision_hash="revision_hash",
        )
        """
        _response = self._raw_client.get_provider_publication_revision(
            service_id, revision_hash, request_options=request_options
        )
        return _response.data

    def pause_exact_provider_publication_activation(
        self,
        service_id: str,
        revision_hash: str,
        *,
        activation_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderPublicationMutationResponse:
        """
        Compensation-only compare-and-swap operation. Both the immutable revision hash and its opaque activation token must match current lifecycle state. A delayed request cannot pause a later resume or rollback activation of the same revision.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        revision_hash : str
            Exact immutable Publication Revision hash.

        activation_token : str
            Token returned for the exact revision activation being compensated. A stale token fails with 409 and cannot pause a later activation of the same revision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current paused lifecycle. Retrying the same exact request is idempotent while the token still identifies current state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.pause_exact_provider_publication_activation(
            service_id="service_id",
            revision_hash="revision_hash",
            activation_token="activation_token",
        )
        """
        _response = self._raw_client.pause_exact_provider_publication_activation(
            service_id, revision_hash, activation_token=activation_token, request_options=request_options
        )
        return _response.data

    def list_provider_publication_operations(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderPublicationOperationsResponse:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationOperationsResponse
            Newest-first bounded operation records.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.list_provider_publication_operations(
            service_id="service_id",
        )
        """
        _response = self._raw_client.list_provider_publication_operations(
            service_id, limit=limit, request_options=request_options
        )
        return _response.data

    def pause_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Idempotent when already paused; cannot pause an unpublished service.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current lifecycle after the pause operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.pause_provider_publication(
            service_id="service_id",
        )
        """
        _response = self._raw_client.pause_provider_publication(service_id, request_options=request_options)
        return _response.data

    def resume_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Idempotent when already active; cannot resume an unpublished service.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current lifecycle after the resume operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.resume_provider_publication(
            service_id="service_id",
        )
        """
        _response = self._raw_client.resume_provider_publication(service_id, request_options=request_options)
        return _response.data

    def unpublish_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Clears the active revision and retains the selected revision for audit and explicit rollback. Direct HTTP calls carry no generic confirmation flag; the native MCP adapter requires `confirm_service_id` to equal the exact service ID before it sends this request.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current unpublished lifecycle; repeated calls are idempotent.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.unpublish_provider_publication(
            service_id="service_id",
        )
        """
        _response = self._raw_client.unpublish_provider_publication(service_id, request_options=request_options)
        return _response.data

    def rollback_provider_publication(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Moves only the activation pointer and restores the provider definition stored with the target revision. It never accepts an unvalidated or cross-service revision.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        revision_hash : str
            Exact immutable Publication Revision hash.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Active lifecycle with the exact target selected.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.rollback_provider_publication(
            service_id="service_id",
            revision_hash="revision_hash",
        )
        """
        _response = self._raw_client.rollback_provider_publication(
            service_id, revision_hash, request_options=request_options
        )
        return _response.data

    def invoke_publication_canary(
        self,
        revision_hash_path_param: str,
        *,
        schema_version: PublicationCanaryRequestV1SchemaVersion,
        revision_hash: str,
        offer_hash: str,
        challenge: str,
        input: typing.Any,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignedPublicationCanaryResultV1:
        """
        Public, concurrency-bounded marketplace/requester canary. The request must identify the exact active offer and revision and provide the exact private fixture input already bound by `local_verification.input_hash`. A successful result is provider-signed and challenge-bound; it is not a Kernel artifact and does not by itself prove marketplace activation.

        Parameters
        ----------
        revision_hash_path_param : str
            Exact immutable Publication Revision hash.

        schema_version : PublicationCanaryRequestV1SchemaVersion

        revision_hash : str

        offer_hash : str

        challenge : str

        input : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignedPublicationCanaryResultV1
            Fresh provider-signed external invocation evidence.

        Examples
        --------
        from fern.provider_control import PublicationCanaryRequestV1SchemaVersion

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_control.invoke_publication_canary(
            revision_hash_path_param="revision_hashPathParam",
            schema_version=PublicationCanaryRequestV1SchemaVersion.FROGLET_PUBLICATION_CANARY_REQUEST_V1,
            revision_hash="revision_hash",
            offer_hash="offer_hash",
            challenge="challenge",
            input={"key": "value"},
        )
        """
        _response = self._raw_client.invoke_publication_canary(
            revision_hash_path_param,
            schema_version=schema_version,
            revision_hash=revision_hash,
            offer_hash=offer_hash,
            challenge=challenge,
            input=input,
            request_options=request_options,
        )
        return _response.data


class AsyncProviderControlClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProviderControlClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProviderControlClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProviderControlClient
        """
        return self._raw_client

    async def list_provider_invitations(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.list_provider_invitations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_provider_invitations(request_options=request_options)
        return _response.data

    async def issue_provider_invitation(
        self, *, name: str, expires_at: int, max_requests: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Returns a random access_token once with Cache-Control no-store; only its SHA-256 hash is stored. Clients send X-Froglet-Access-Token on quote and deal creation over HTTPS. A normal invocation consumes two requests; refused or failed requests also count. This is provider-wide access, not a per-service grant or operator authority. It does not bypass the provider's persistent global allowances. Credentials never belong in URLs.

        Parameters
        ----------
        name : str

        expires_at : int
            Unix seconds; future expiry within 30 days.

        max_requests : int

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.issue_provider_invitation(
                name="name",
                expires_at=1,
                max_requests=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_provider_invitation(
            name=name, expires_at=expires_at, max_requests=max_requests, request_options=request_options
        )
        return _response.data

    async def revoke_provider_invitation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.revoke_provider_invitation(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_provider_invitation(id, request_options=request_options)
        return _response.data

    async def provider_safeguard_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderSafeguardStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderSafeguardStatusResponse
            Effective access policy, durable usage and pause, storage checks, active deals, and process-lifetime quota decisions. Runtime reservations are not cloud currency.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.provider_safeguard_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.provider_safeguard_status(request_options=request_options)
        return _response.data

    async def update_provider_pause(
        self,
        *,
        paused: bool,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        paused : bool

        reason : typing.Optional[str]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.update_provider_pause(
                paused=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_provider_pause(
            paused=paused, reason=reason, request_options=request_options
        )
        return _response.data

    async def prune_provider_disposable_cache(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.prune_provider_disposable_cache()


        asyncio.run(main())
        """
        _response = await self._raw_client.prune_provider_disposable_cache(request_options=request_options)
        return _response.data

    async def publish_provider_artifact(
        self,
        *,
        service_id: str,
        price_sats: int,
        schema_version: typing.Optional[ProviderControlPublishArtifactRequestSchemaVersion] = OMIT,
        offer_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        artifact_path: typing.Optional[str] = OMIT,
        wasm_module_hex: typing.Optional[str] = OMIT,
        inline_source: typing.Optional[str] = OMIT,
        python_bundle: typing.Optional[LockedPythonBundleEnvelopeV1] = OMIT,
        source_kind: typing.Optional[str] = OMIT,
        oci_reference: typing.Optional[str] = OMIT,
        oci_digest: typing.Optional[str] = OMIT,
        runtime: typing.Optional[str] = OMIT,
        package_kind: typing.Optional[str] = OMIT,
        entrypoint_kind: typing.Optional[str] = OMIT,
        entrypoint: typing.Optional[str] = OMIT,
        contract_version: typing.Optional[str] = OMIT,
        mounts: typing.Optional[typing.Sequence[PublicationMount]] = OMIT,
        capabilities: typing.Optional[typing.Sequence[str]] = OMIT,
        data_source: typing.Optional[PublicationDataSource] = OMIT,
        build_evidence: typing.Optional[PublicationBuildEvidenceV1] = OMIT,
        summary: typing.Optional[str] = OMIT,
        starter: typing.Optional[str] = OMIT,
        mode: typing.Optional[ProviderControlPublishArtifactRequestMode] = OMIT,
        base_fee_msat: typing.Optional[int] = OMIT,
        success_fee_msat: typing.Optional[int] = OMIT,
        settlement_method: typing.Optional[PublicationSettlement] = OMIT,
        price_currency: typing.Optional[PublicationCurrency] = OMIT,
        limits: typing.Optional[PublicationLimits] = OMIT,
        publication_state: typing.Optional[ProviderControlPublishArtifactRequestPublicationState] = OMIT,
        input_schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        output_schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        verification: typing.Optional[VerificationFixture] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderControlMutationResponse:
        """
        Provider-control endpoint for publishing a locally built artifact as a named service through `froglet.publication-intent.v1`. When a private verification fixture is supplied, the provider executes it locally before persistence and returns `LocalVerificationEvidence` plus a `froglet.publication-revision.v1` signed statement. These are application-layer publication records, not Kernel artifacts. `starter`, `input_schema`, and `output_schema` are client guidance metadata and do not replace handler-side validation.

        Parameters
        ----------
        service_id : str
            Named service identifier to expose in the provider catalog.

        price_sats : int
            Legacy whole-unit success amount. When `success_fee_msat` is also supplied it must equal `price_sats * 1000`.

        schema_version : typing.Optional[ProviderControlPublishArtifactRequestSchemaVersion]
            Required for current authoring adapters; legacy direct clients may omit it.

        offer_id : typing.Optional[str]
            Optional offer id; defaults to `service_id`.

        project_id : typing.Optional[str]
            Optional project identifier retained in provider metadata.

        artifact_path : typing.Optional[str]
            Local artifact path for Wasm modules or Python source.

        wasm_module_hex : typing.Optional[str]
            Inline Wasm module bytes encoded as hex.

        inline_source : typing.Optional[str]
            Compatibility-only raw Python source for `runtime=python package_kind=inline_source`. Current authoring adapters submit `python_bundle` instead.

        python_bundle : typing.Optional[LockedPythonBundleEnvelopeV1]
            Current provider-private locked Python package. It is mutually exclusive with raw `inline_source`, data, Wasm, and OCI source fields and requires matching `build_evidence`.

        source_kind : typing.Optional[str]
            Optional informational source classification retained by the provider.

        oci_reference : typing.Optional[str]
            OCI image reference for `package_kind=oci_image`.

        oci_digest : typing.Optional[str]
            Digest pin for the OCI image.

        runtime : typing.Optional[str]
            Runtime hint, for example `wasm`, `python`, or `container`.

        package_kind : typing.Optional[str]
            Package kind, for example `inline_module`, `inline_source`, or `oci_image`.

        entrypoint_kind : typing.Optional[str]
            Entrypoint kind, for example `handler`, `script`, `module`, or `builtin`.

        entrypoint : typing.Optional[str]
            Entrypoint path or identifier.

        contract_version : typing.Optional[str]
            Execution contract version for the service.

        mounts : typing.Optional[typing.Sequence[PublicationMount]]
            Authoring mount handles must be unique within the intent.

        capabilities : typing.Optional[typing.Sequence[str]]
            Provider-required capability strings such as `compute.gpu`.

        data_source : typing.Optional[PublicationDataSource]
            Typed native read-only data snapshot; mutually exclusive with executable artifact fields. CSV package identity binds both bytes and the explicit schema.

        build_evidence : typing.Optional[PublicationBuildEvidenceV1]
            Local builder evidence validated against the resulting package binding.

        summary : typing.Optional[str]
            Human-readable service summary.

        starter : typing.Optional[str]
            Compact JSON example input for LLM/client guidance; not stronger than `input_schema`.

        mode : typing.Optional[ProviderControlPublishArtifactRequestMode]

        base_fee_msat : typing.Optional[int]
            Raw base leg bound into the signed offer. Divide by 1000 for the currency minor-unit amount shown in a Publication Revision.

        success_fee_msat : typing.Optional[int]
            Raw success leg bound into the signed offer. Divide by 1000 for the currency minor-unit amount shown in a Publication Revision.

        settlement_method : typing.Optional[PublicationSettlement]

        price_currency : typing.Optional[PublicationCurrency]

        limits : typing.Optional[PublicationLimits]

        publication_state : typing.Optional[ProviderControlPublishArtifactRequestPublicationState]

        input_schema : typing.Optional[typing.Dict[str, typing.Any]]

        output_schema : typing.Optional[typing.Dict[str, typing.Any]]

        verification : typing.Optional[VerificationFixture]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderControlMutationResponse
            Published offer metadata and signed artifact references. Local verification and publication revision evidence are present only when a verification fixture ran successfully.

        Examples
        --------
        import asyncio

        from fern.provider_control import (
            ProviderControlPublishArtifactRequestMode,
            ProviderControlPublishArtifactRequestSchemaVersion,
        )

        from fern import (
            AsyncFernApi,
            PublicationCurrency,
            PublicationLimits,
            PublicationSettlement,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.publish_provider_artifact(
                schema_version=ProviderControlPublishArtifactRequestSchemaVersion.FROGLET_PUBLICATION_INTENT_V1,
                service_id="echo-json",
                inline_source="def handler(event, context):\n    return event\n",
                runtime="python",
                package_kind="inline_source",
                entrypoint_kind="handler",
                entrypoint="handler",
                contract_version="froglet.python.handler_json.v1",
                capabilities=["capabilities"],
                mode=ProviderControlPublishArtifactRequestMode.SYNC,
                price_sats=0,
                settlement_method=PublicationSettlement.NONE,
                price_currency=PublicationCurrency.SAT,
                limits=PublicationLimits(
                    max_input_bytes=16384,
                    max_runtime_ms=5000,
                    max_memory_bytes=16777216,
                    max_output_bytes=16384,
                    fuel_limit=0,
                ),
                verification={
                    "input": {"message": "hello"},
                    "expected_output": {"message": "hello"},
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_provider_artifact(
            service_id=service_id,
            price_sats=price_sats,
            schema_version=schema_version,
            offer_id=offer_id,
            project_id=project_id,
            artifact_path=artifact_path,
            wasm_module_hex=wasm_module_hex,
            inline_source=inline_source,
            python_bundle=python_bundle,
            source_kind=source_kind,
            oci_reference=oci_reference,
            oci_digest=oci_digest,
            runtime=runtime,
            package_kind=package_kind,
            entrypoint_kind=entrypoint_kind,
            entrypoint=entrypoint,
            contract_version=contract_version,
            mounts=mounts,
            capabilities=capabilities,
            data_source=data_source,
            build_evidence=build_evidence,
            summary=summary,
            starter=starter,
            mode=mode,
            base_fee_msat=base_fee_msat,
            success_fee_msat=success_fee_msat,
            settlement_method=settlement_method,
            price_currency=price_currency,
            limits=limits,
            publication_state=publication_state,
            input_schema=input_schema,
            output_schema=output_schema,
            verification=verification,
            request_options=request_options,
        )
        return _response.data

    async def get_managed_publication_package_request(
        self,
        *,
        bundle: ManagedPublicationBundle,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Read-only target/profile lookup returning the canonical package request and digest-verified base OCI manifest/config bytes.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        target : str

        profile : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Exact package request plus base manifest/config base64.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.get_managed_publication_package_request(
                bundle={"key": "value"},
                target="target",
                profile="profile",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_managed_publication_package_request(
            bundle=bundle, target=target, profile=profile, request_options=request_options
        )
        return _response.data

    async def plan_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        package: ManagedPublicationPackage,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationPlan:
        """
        Read-only external-operator planning; no registry, host, DNS, or cloud mutation is allowed.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        package : ManagedPublicationPackage

        target : str

        profile : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationPlan
            Exact approval-bound plan.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.plan_managed_publication(
                bundle={"key": "value"},
                package={"key": "value"},
                target="target",
                profile="profile",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.plan_managed_publication(
            bundle=bundle, package=package, target=target, profile=profile, request_options=request_options
        )
        return _response.data

    async def upload_managed_publication_image(
        self,
        *,
        plan: ManagedPublicationPlan,
        layout: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        plan : ManagedPublicationPlan

        layout : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Registry exposes the exact digest-addressed manifest.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ManagedPublicationPlan

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.upload_managed_publication_image(
                plan=ManagedPublicationPlan(
                    plan_hash="plan_hash",
                    payload={"key": "value"},
                ),
                layout={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_managed_publication_image(
            plan=plan, layout=layout, request_options=request_options
        )
        return _response.data

    async def prepare_managed_publication_durably(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationOperationRecord:
        """
        Idempotent compare-and-match gate required before registry upload; a different plan or consent conflicts.

        Parameters
        ----------
        plan : ManagedPublicationPlan

        consent_hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Exact plan and consent are durable; an existing matching operation returns its current phase for idempotent resume.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ManagedPublicationPlan

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.prepare_managed_publication_durably(
                plan=ManagedPublicationPlan(
                    plan_hash="plan_hash",
                    payload={"key": "value"},
                ),
                consent_hash="consent_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.prepare_managed_publication_durably(
            plan=plan, consent_hash=consent_hash, request_options=request_options
        )
        return _response.data

    async def build_managed_publication_capsule(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        revision_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationCapsule:
        """
        Read-only derivation of an endpoint-specific Descriptor/Offer/Revision from one exact locally verified source revision.

        Parameters
        ----------
        plan : ManagedPublicationPlan

        consent_hash : str

        revision_hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationCapsule
            Self-contained exact managed capsule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ManagedPublicationPlan

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.build_managed_publication_capsule(
                plan=ManagedPublicationPlan(
                    plan_hash="plan_hash",
                    payload={"key": "value"},
                ),
                consent_hash="consent_hash",
                revision_hash="revision_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.build_managed_publication_capsule(
            plan=plan, consent_hash=consent_hash, revision_hash=revision_hash, request_options=request_options
        )
        return _response.data

    async def import_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Managed-runner endpoint. It verifies paired identity, target configuration, private local fixture, Descriptor/Offer binding, and byte-identical Revision before atomic persistence.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        capsule : ManagedPublicationCapsule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Exact managed Revision is active on this node.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.import_managed_publication(
                bundle={"key": "value"},
                capsule={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_managed_publication(
            bundle=bundle, capsule=capsule, request_options=request_options
        )
        return _response.data

    async def activate_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationOperationRecord:
        """
        Records every external phase before mutation, executes only exact approval hashes, and invokes pre-approved compensation on failure.

        Parameters
        ----------
        bundle : ManagedPublicationBundle

        capsule : ManagedPublicationCapsule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Deployment reached exact remote-canary verification.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.activate_managed_publication(
                bundle={"key": "value"},
                capsule={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.activate_managed_publication(
            bundle=bundle, capsule=capsule, request_options=request_options
        )
        return _response.data

    async def get_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Validated durable operation record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.get_managed_publication_operation(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_managed_publication_operation(
            operation_id, request_options=request_options
        )
        return _response.data

    async def reconcile_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Uses read-only adapter status; unknown outcomes are not blindly replayed.

        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Reconciled to a proven canary-verified or compensated state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.reconcile_managed_publication_operation(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reconcile_managed_publication_operation(
            operation_id, request_options=request_options
        )
        return _response.data

    async def compensate_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Compensation is durably proven or was already complete.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.compensate_managed_publication_operation(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compensate_managed_publication_operation(
            operation_id, request_options=request_options
        )
        return _response.data

    async def begin_managed_publication_registration(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Registration phase is durable and idempotent.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.begin_managed_publication_registration(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.begin_managed_publication_registration(
            operation_id, request_options=request_options
        )
        return _response.data

    async def complete_managed_publication_registration(
        self,
        operation_id: str,
        *,
        marketplace_url: str,
        status: ManagedPublicationRegistrationStatus,
        provider_id: str,
        validated_offer_hash: str,
        validated_revision_hash: str,
        registered_at_epoch_seconds: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedPublicationOperationRecord:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        marketplace_url : str

        status : ManagedPublicationRegistrationStatus

        provider_id : str

        validated_offer_hash : str

        validated_revision_hash : str

        registered_at_epoch_seconds : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedPublicationOperationRecord
            Operation is active with exact normalized registration evidence.

        Examples
        --------
        import asyncio

        from fern.provider_control import ManagedPublicationRegistrationStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.complete_managed_publication_registration(
                operation_id="operation_id",
                marketplace_url="marketplace_url",
                status=ManagedPublicationRegistrationStatus.ACTIVE,
                provider_id="provider_id",
                validated_offer_hash="validated_offer_hash",
                validated_revision_hash="validated_revision_hash",
                registered_at_epoch_seconds=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_managed_publication_registration(
            operation_id,
            marketplace_url=marketplace_url,
            status=status,
            provider_id=provider_id,
            validated_offer_hash=validated_offer_hash,
            validated_revision_hash=validated_revision_hash,
            registered_at_epoch_seconds=registered_at_epoch_seconds,
            request_options=request_options,
        )
        return _response.data

    async def activate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RelayTransportActivationResponse:
        """
        Atomically validates and persists the exact service, revision, activation token, approval-bound public URL, and exact relay control endpoint, then opens or shares the relay tunnel and waits for that exact endpoint to report `up`. Repeating the same request is idempotent. Configuration alone never calls this endpoint and never opens forwarding.

        Parameters
        ----------
        service_id : str

        revision_hash : str

        activation_token : str

        public_url : str

        relay_control_url : str
            Exact configured relay control endpoint approved by the caller; non-TLS WS is accepted only for literal loopback development endpoints.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RelayTransportActivationResponse
            Exact grant is durable and the endpoint is live.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.activate_exact_relay_transport_grant(
                service_id="service_id",
                revision_hash="revision_hash",
                activation_token="activation_token",
                public_url="public_url",
                relay_control_url="relay_control_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.activate_exact_relay_transport_grant(
            service_id=service_id,
            revision_hash=revision_hash,
            activation_token=activation_token,
            public_url=public_url,
            relay_control_url=relay_control_url,
            request_options=request_options,
        )
        return _response.data

    async def deactivate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RelayTransportDeactivationResponse:
        """
        Compare-and-delete withdrawal for one exact activation. The shared tunnel stays online while any other exact publication grant remains.

        Parameters
        ----------
        service_id : str

        revision_hash : str

        activation_token : str

        public_url : str

        relay_control_url : str
            Exact configured relay control endpoint approved by the caller; non-TLS WS is accepted only for literal loopback development endpoints.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RelayTransportDeactivationResponse
            Grant is absent after this idempotent request.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.deactivate_exact_relay_transport_grant(
                service_id="service_id",
                revision_hash="revision_hash",
                activation_token="activation_token",
                public_url="public_url",
                relay_control_url="relay_control_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deactivate_exact_relay_transport_grant(
            service_id=service_id,
            revision_hash=revision_hash,
            activation_token=activation_token,
            public_url=public_url,
            relay_control_url=relay_control_url,
            request_options=request_options,
        )
        return _response.data

    async def list_provider_publications(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationsResponse:
        """
        Returns the provider-local activation state for services that have a verified immutable Publication Revision. Legacy offers without such a revision are not synthesized into this list.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationsResponse
            Bounded lifecycle list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.list_provider_publications()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_provider_publications(limit=limit, request_options=request_options)
        return _response.data

    async def get_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationResponse:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationResponse
            Exact service lifecycle.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.get_provider_publication(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_provider_publication(service_id, request_options=request_options)
        return _response.data

    async def list_provider_publication_revisions(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderPublicationRevisionsResponse:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationRevisionsResponse
            Newest-first bounded immutable revision history.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.list_provider_publication_revisions(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_provider_publication_revisions(
            service_id, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_provider_publication_revision(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationRevisionResponse:
        """
        Loads the exact revision, verifies its signature and stored metadata, and fails with 500 rather than returning corrupt local state.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        revision_hash : str
            Exact immutable Publication Revision hash.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationRevisionResponse
            Verified stored revision.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.get_provider_publication_revision(
                service_id="service_id",
                revision_hash="revision_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_provider_publication_revision(
            service_id, revision_hash, request_options=request_options
        )
        return _response.data

    async def pause_exact_provider_publication_activation(
        self,
        service_id: str,
        revision_hash: str,
        *,
        activation_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderPublicationMutationResponse:
        """
        Compensation-only compare-and-swap operation. Both the immutable revision hash and its opaque activation token must match current lifecycle state. A delayed request cannot pause a later resume or rollback activation of the same revision.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        revision_hash : str
            Exact immutable Publication Revision hash.

        activation_token : str
            Token returned for the exact revision activation being compensated. A stale token fails with 409 and cannot pause a later activation of the same revision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current paused lifecycle. Retrying the same exact request is idempotent while the token still identifies current state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.pause_exact_provider_publication_activation(
                service_id="service_id",
                revision_hash="revision_hash",
                activation_token="activation_token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_exact_provider_publication_activation(
            service_id, revision_hash, activation_token=activation_token, request_options=request_options
        )
        return _response.data

    async def list_provider_publication_operations(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderPublicationOperationsResponse:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationOperationsResponse
            Newest-first bounded operation records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.list_provider_publication_operations(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_provider_publication_operations(
            service_id, limit=limit, request_options=request_options
        )
        return _response.data

    async def pause_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Idempotent when already paused; cannot pause an unpublished service.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current lifecycle after the pause operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.pause_provider_publication(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_provider_publication(service_id, request_options=request_options)
        return _response.data

    async def resume_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Idempotent when already active; cannot resume an unpublished service.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current lifecycle after the resume operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.resume_provider_publication(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_provider_publication(service_id, request_options=request_options)
        return _response.data

    async def unpublish_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Clears the active revision and retains the selected revision for audit and explicit rollback. Direct HTTP calls carry no generic confirmation flag; the native MCP adapter requires `confirm_service_id` to equal the exact service ID before it sends this request.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Current unpublished lifecycle; repeated calls are idempotent.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.unpublish_provider_publication(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unpublish_provider_publication(service_id, request_options=request_options)
        return _response.data

    async def rollback_provider_publication(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderPublicationMutationResponse:
        """
        Moves only the activation pointer and restores the provider definition stored with the target revision. It never accepts an unvalidated or cross-service revision.

        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        revision_hash : str
            Exact immutable Publication Revision hash.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderPublicationMutationResponse
            Active lifecycle with the exact target selected.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.rollback_provider_publication(
                service_id="service_id",
                revision_hash="revision_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rollback_provider_publication(
            service_id, revision_hash, request_options=request_options
        )
        return _response.data

    async def invoke_publication_canary(
        self,
        revision_hash_path_param: str,
        *,
        schema_version: PublicationCanaryRequestV1SchemaVersion,
        revision_hash: str,
        offer_hash: str,
        challenge: str,
        input: typing.Any,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignedPublicationCanaryResultV1:
        """
        Public, concurrency-bounded marketplace/requester canary. The request must identify the exact active offer and revision and provide the exact private fixture input already bound by `local_verification.input_hash`. A successful result is provider-signed and challenge-bound; it is not a Kernel artifact and does not by itself prove marketplace activation.

        Parameters
        ----------
        revision_hash_path_param : str
            Exact immutable Publication Revision hash.

        schema_version : PublicationCanaryRequestV1SchemaVersion

        revision_hash : str

        offer_hash : str

        challenge : str

        input : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignedPublicationCanaryResultV1
            Fresh provider-signed external invocation evidence.

        Examples
        --------
        import asyncio

        from fern.provider_control import PublicationCanaryRequestV1SchemaVersion

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_control.invoke_publication_canary(
                revision_hash_path_param="revision_hashPathParam",
                schema_version=PublicationCanaryRequestV1SchemaVersion.FROGLET_PUBLICATION_CANARY_REQUEST_V1,
                revision_hash="revision_hash",
                offer_hash="offer_hash",
                challenge="challenge",
                input={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invoke_publication_canary(
            revision_hash_path_param,
            schema_version=schema_version,
            revision_hash=revision_hash,
            offer_hash=offer_hash,
            challenge=challenge,
            input=input,
            request_options=request_options,
        )
        return _response.data
