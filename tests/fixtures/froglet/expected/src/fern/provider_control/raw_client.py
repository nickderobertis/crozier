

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
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.precondition_error import PreconditionError
from ..errors.precondition_failed_error import PreconditionFailedError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..errors.unsupported_media_type_error import UnsupportedMediaTypeError
from ..types.error import Error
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProviderControlClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_provider_invitations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/invites",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def issue_provider_invitation(
        self, *, name: str, expires_at: int, max_requests: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/invites",
            method="POST",
            json={
                "name": name,
                "expires_at": expires_at,
                "max_requests": max_requests,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def revoke_provider_invitation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/invites/{encode_path_param(id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def provider_safeguard_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderSafeguardStatusResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProviderSafeguardStatusResponse]
            Effective access policy, durable usage and pause, storage checks, active deals, and process-lifetime quota decisions. Runtime reservations are not cloud currency.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/usage",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderSafeguardStatusResponse,
                    parse_obj_as(
                        type_=ProviderSafeguardStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def update_provider_pause(
        self,
        *,
        paused: bool,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        paused : bool

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/control",
            method="POST",
            json={
                "paused": paused,
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def prune_provider_disposable_cache(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/maintenance",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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
    ) -> HttpResponse[ProviderControlMutationResponse]:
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
        HttpResponse[ProviderControlMutationResponse]
            Published offer metadata and signed artifact references. Local verification and publication revision evidence are present only when a verification fixture ran successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/artifacts/publish",
            method="POST",
            json={
                "schema_version": schema_version,
                "service_id": service_id,
                "offer_id": offer_id,
                "project_id": project_id,
                "artifact_path": artifact_path,
                "wasm_module_hex": wasm_module_hex,
                "inline_source": inline_source,
                "python_bundle": convert_and_respect_annotation_metadata(
                    object_=python_bundle, annotation=LockedPythonBundleEnvelopeV1, direction="write"
                ),
                "source_kind": source_kind,
                "oci_reference": oci_reference,
                "oci_digest": oci_digest,
                "runtime": runtime,
                "package_kind": package_kind,
                "entrypoint_kind": entrypoint_kind,
                "entrypoint": entrypoint,
                "contract_version": contract_version,
                "mounts": convert_and_respect_annotation_metadata(
                    object_=mounts, annotation=typing.Sequence[PublicationMount], direction="write"
                ),
                "capabilities": capabilities,
                "data_source": convert_and_respect_annotation_metadata(
                    object_=data_source, annotation=PublicationDataSource, direction="write"
                ),
                "build_evidence": convert_and_respect_annotation_metadata(
                    object_=build_evidence, annotation=PublicationBuildEvidenceV1, direction="write"
                ),
                "summary": summary,
                "starter": starter,
                "mode": mode,
                "price_sats": price_sats,
                "base_fee_msat": base_fee_msat,
                "success_fee_msat": success_fee_msat,
                "settlement_method": settlement_method,
                "price_currency": price_currency,
                "limits": convert_and_respect_annotation_metadata(
                    object_=limits, annotation=PublicationLimits, direction="write"
                ),
                "publication_state": publication_state,
                "input_schema": input_schema,
                "output_schema": output_schema,
                "verification": convert_and_respect_annotation_metadata(
                    object_=verification, annotation=VerificationFixture, direction="write"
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
                    ProviderControlMutationResponse,
                    parse_obj_as(
                        type_=ProviderControlMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def get_managed_publication_package_request(
        self,
        *,
        bundle: ManagedPublicationBundle,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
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
        HttpResponse[typing.Dict[str, typing.Any]]
            Exact package request plus base manifest/config base64.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/package-request",
            method="POST",
            json={
                "bundle": bundle,
                "target": target,
                "profile": profile,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def plan_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        package: ManagedPublicationPackage,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ManagedPublicationPlan]:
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
        HttpResponse[ManagedPublicationPlan]
            Exact approval-bound plan.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/plan",
            method="POST",
            json={
                "bundle": bundle,
                "package": package,
                "target": target,
                "profile": profile,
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
                    ManagedPublicationPlan,
                    parse_obj_as(
                        type_=ManagedPublicationPlan,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def upload_managed_publication_image(
        self,
        *,
        plan: ManagedPublicationPlan,
        layout: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        plan : ManagedPublicationPlan

        layout : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Registry exposes the exact digest-addressed manifest.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/upload",
            method="POST",
            json={
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ManagedPublicationPlan, direction="write"
                ),
                "layout": layout,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def prepare_managed_publication_durably(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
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
        HttpResponse[ManagedPublicationOperationRecord]
            Exact plan and consent are durable; an existing matching operation returns its current phase for idempotent resume.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/prepare",
            method="POST",
            json={
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ManagedPublicationPlan, direction="write"
                ),
                "consent_hash": consent_hash,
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
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def build_managed_publication_capsule(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        revision_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ManagedPublicationCapsule]:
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
        HttpResponse[ManagedPublicationCapsule]
            Self-contained exact managed capsule.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/capsule",
            method="POST",
            json={
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ManagedPublicationPlan, direction="write"
                ),
                "consent_hash": consent_hash,
                "revision_hash": revision_hash,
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
                    ManagedPublicationCapsule,
                    parse_obj_as(
                        type_=ManagedPublicationCapsule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def import_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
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
        HttpResponse[typing.Dict[str, typing.Any]]
            Exact managed Revision is active on this node.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/import",
            method="POST",
            json={
                "bundle": bundle,
                "capsule": capsule,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 412:
                raise PreconditionFailedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def activate_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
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
        HttpResponse[ManagedPublicationOperationRecord]
            Deployment reached exact remote-canary verification.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/activate",
            method="POST",
            json={
                "bundle": bundle,
                "capsule": capsule,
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
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ManagedPublicationOperationRecord]
            Validated durable operation record.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def reconcile_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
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
        HttpResponse[ManagedPublicationOperationRecord]
            Reconciled to a proven canary-verified or compensated state.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/reconcile",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def compensate_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ManagedPublicationOperationRecord]
            Compensation is durably proven or was already complete.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/compensate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def begin_managed_publication_registration(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ManagedPublicationOperationRecord]
            Registration phase is durable and idempotent.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/registering",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
    ) -> HttpResponse[ManagedPublicationOperationRecord]:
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
        HttpResponse[ManagedPublicationOperationRecord]
            Operation is active with exact normalized registration evidence.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/complete",
            method="POST",
            json={
                "marketplace_url": marketplace_url,
                "status": status,
                "provider_id": provider_id,
                "validated_offer_hash": validated_offer_hash,
                "validated_revision_hash": validated_revision_hash,
                "registered_at_epoch_seconds": registered_at_epoch_seconds,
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
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def activate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RelayTransportActivationResponse]:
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
        HttpResponse[RelayTransportActivationResponse]
            Exact grant is durable and the endpoint is live.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/transports/relay/activate",
            method="POST",
            json={
                "service_id": service_id,
                "revision_hash": revision_hash,
                "activation_token": activation_token,
                "public_url": public_url,
                "relay_control_url": relay_control_url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RelayTransportActivationResponse,
                    parse_obj_as(
                        type_=RelayTransportActivationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def deactivate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RelayTransportDeactivationResponse]:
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
        HttpResponse[RelayTransportDeactivationResponse]
            Grant is absent after this idempotent request.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/transports/relay/deactivate",
            method="POST",
            json={
                "service_id": service_id,
                "revision_hash": revision_hash,
                "activation_token": activation_token,
                "public_url": public_url,
                "relay_control_url": relay_control_url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RelayTransportDeactivationResponse,
                    parse_obj_as(
                        type_=RelayTransportDeactivationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def list_provider_publications(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationsResponse]:
        """
        Returns the provider-local activation state for services that have a verified immutable Publication Revision. Legacy offers without such a revision are not synthesized into this list.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProviderPublicationsResponse]
            Bounded lifecycle list.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/publications",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationsResponse,
                    parse_obj_as(
                        type_=ProviderPublicationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationResponse]:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProviderPublicationResponse]
            Exact service lifecycle.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def list_provider_publication_revisions(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProviderPublicationRevisionsResponse]:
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
        HttpResponse[ProviderPublicationRevisionsResponse]
            Newest-first bounded immutable revision history.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/revisions",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationRevisionsResponse,
                    parse_obj_as(
                        type_=ProviderPublicationRevisionsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_provider_publication_revision(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationRevisionResponse]:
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
        HttpResponse[ProviderPublicationRevisionResponse]
            Verified stored revision.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/revisions/{encode_path_param(revision_hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationRevisionResponse,
                    parse_obj_as(
                        type_=ProviderPublicationRevisionResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def pause_exact_provider_publication_activation(
        self,
        service_id: str,
        revision_hash: str,
        *,
        activation_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProviderPublicationMutationResponse]:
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
        HttpResponse[ProviderPublicationMutationResponse]
            Current paused lifecycle. Retrying the same exact request is idempotent while the token still identifies current state.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/revisions/{encode_path_param(revision_hash)}/pause",
            method="POST",
            json={
                "activation_token": activation_token,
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
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 415:
                raise UnsupportedMediaTypeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def list_provider_publication_operations(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProviderPublicationOperationsResponse]:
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
        HttpResponse[ProviderPublicationOperationsResponse]
            Newest-first bounded operation records.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/logs",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationOperationsResponse,
                    parse_obj_as(
                        type_=ProviderPublicationOperationsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def pause_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationMutationResponse]:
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
        HttpResponse[ProviderPublicationMutationResponse]
            Current lifecycle after the pause operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/pause",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def resume_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationMutationResponse]:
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
        HttpResponse[ProviderPublicationMutationResponse]
            Current lifecycle after the resume operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/resume",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def unpublish_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationMutationResponse]:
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
        HttpResponse[ProviderPublicationMutationResponse]
            Current unpublished lifecycle; repeated calls are idempotent.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/unpublish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def rollback_provider_publication(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderPublicationMutationResponse]:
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
        HttpResponse[ProviderPublicationMutationResponse]
            Active lifecycle with the exact target selected.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/rollback/{encode_path_param(revision_hash)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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
    ) -> HttpResponse[SignedPublicationCanaryResultV1]:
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
        HttpResponse[SignedPublicationCanaryResultV1]
            Fresh provider-signed external invocation evidence.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/publications/{encode_path_param(revision_hash_path_param)}/canary",
            method="POST",
            json={
                "schema_version": schema_version,
                "revision_hash": revision_hash,
                "offer_hash": offer_hash,
                "challenge": challenge,
                "input": input,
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
                    SignedPublicationCanaryResultV1,
                    parse_obj_as(
                        type_=SignedPublicationCanaryResultV1,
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
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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


class AsyncRawProviderControlClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_provider_invitations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/invites",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def issue_provider_invitation(
        self, *, name: str, expires_at: int, max_requests: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/invites",
            method="POST",
            json={
                "name": name,
                "expires_at": expires_at,
                "max_requests": max_requests,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def revoke_provider_invitation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/invites/{encode_path_param(id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def provider_safeguard_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderSafeguardStatusResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProviderSafeguardStatusResponse]
            Effective access policy, durable usage and pause, storage checks, active deals, and process-lifetime quota decisions. Runtime reservations are not cloud currency.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/usage",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderSafeguardStatusResponse,
                    parse_obj_as(
                        type_=ProviderSafeguardStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def update_provider_pause(
        self,
        *,
        paused: bool,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        paused : bool

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/control",
            method="POST",
            json={
                "paused": paused,
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def prune_provider_disposable_cache(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/maintenance",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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
    ) -> AsyncHttpResponse[ProviderControlMutationResponse]:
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
        AsyncHttpResponse[ProviderControlMutationResponse]
            Published offer metadata and signed artifact references. Local verification and publication revision evidence are present only when a verification fixture ran successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/artifacts/publish",
            method="POST",
            json={
                "schema_version": schema_version,
                "service_id": service_id,
                "offer_id": offer_id,
                "project_id": project_id,
                "artifact_path": artifact_path,
                "wasm_module_hex": wasm_module_hex,
                "inline_source": inline_source,
                "python_bundle": convert_and_respect_annotation_metadata(
                    object_=python_bundle, annotation=LockedPythonBundleEnvelopeV1, direction="write"
                ),
                "source_kind": source_kind,
                "oci_reference": oci_reference,
                "oci_digest": oci_digest,
                "runtime": runtime,
                "package_kind": package_kind,
                "entrypoint_kind": entrypoint_kind,
                "entrypoint": entrypoint,
                "contract_version": contract_version,
                "mounts": convert_and_respect_annotation_metadata(
                    object_=mounts, annotation=typing.Sequence[PublicationMount], direction="write"
                ),
                "capabilities": capabilities,
                "data_source": convert_and_respect_annotation_metadata(
                    object_=data_source, annotation=PublicationDataSource, direction="write"
                ),
                "build_evidence": convert_and_respect_annotation_metadata(
                    object_=build_evidence, annotation=PublicationBuildEvidenceV1, direction="write"
                ),
                "summary": summary,
                "starter": starter,
                "mode": mode,
                "price_sats": price_sats,
                "base_fee_msat": base_fee_msat,
                "success_fee_msat": success_fee_msat,
                "settlement_method": settlement_method,
                "price_currency": price_currency,
                "limits": convert_and_respect_annotation_metadata(
                    object_=limits, annotation=PublicationLimits, direction="write"
                ),
                "publication_state": publication_state,
                "input_schema": input_schema,
                "output_schema": output_schema,
                "verification": convert_and_respect_annotation_metadata(
                    object_=verification, annotation=VerificationFixture, direction="write"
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
                    ProviderControlMutationResponse,
                    parse_obj_as(
                        type_=ProviderControlMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def get_managed_publication_package_request(
        self,
        *,
        bundle: ManagedPublicationBundle,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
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
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Exact package request plus base manifest/config base64.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/package-request",
            method="POST",
            json={
                "bundle": bundle,
                "target": target,
                "profile": profile,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def plan_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        package: ManagedPublicationPackage,
        target: str,
        profile: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ManagedPublicationPlan]:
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
        AsyncHttpResponse[ManagedPublicationPlan]
            Exact approval-bound plan.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/plan",
            method="POST",
            json={
                "bundle": bundle,
                "package": package,
                "target": target,
                "profile": profile,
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
                    ManagedPublicationPlan,
                    parse_obj_as(
                        type_=ManagedPublicationPlan,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def upload_managed_publication_image(
        self,
        *,
        plan: ManagedPublicationPlan,
        layout: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        plan : ManagedPublicationPlan

        layout : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Registry exposes the exact digest-addressed manifest.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/upload",
            method="POST",
            json={
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ManagedPublicationPlan, direction="write"
                ),
                "layout": layout,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def prepare_managed_publication_durably(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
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
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Exact plan and consent are durable; an existing matching operation returns its current phase for idempotent resume.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/prepare",
            method="POST",
            json={
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ManagedPublicationPlan, direction="write"
                ),
                "consent_hash": consent_hash,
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
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def build_managed_publication_capsule(
        self,
        *,
        plan: ManagedPublicationPlan,
        consent_hash: str,
        revision_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ManagedPublicationCapsule]:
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
        AsyncHttpResponse[ManagedPublicationCapsule]
            Self-contained exact managed capsule.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/capsule",
            method="POST",
            json={
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ManagedPublicationPlan, direction="write"
                ),
                "consent_hash": consent_hash,
                "revision_hash": revision_hash,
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
                    ManagedPublicationCapsule,
                    parse_obj_as(
                        type_=ManagedPublicationCapsule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def import_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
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
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Exact managed Revision is active on this node.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/import",
            method="POST",
            json={
                "bundle": bundle,
                "capsule": capsule,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 412:
                raise PreconditionFailedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def activate_managed_publication(
        self,
        *,
        bundle: ManagedPublicationBundle,
        capsule: ManagedPublicationCapsule,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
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
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Deployment reached exact remote-canary verification.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/managed-publications/activate",
            method="POST",
            json={
                "bundle": bundle,
                "capsule": capsule,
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
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Validated durable operation record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def reconcile_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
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
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Reconciled to a proven canary-verified or compensated state.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/reconcile",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def compensate_managed_publication_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Compensation is durably proven or was already complete.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/compensate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def begin_managed_publication_registration(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
        """
        Parameters
        ----------
        operation_id : str
            Domain-separated Managed Publication operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Registration phase is durable and idempotent.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/registering",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
    ) -> AsyncHttpResponse[ManagedPublicationOperationRecord]:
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
        AsyncHttpResponse[ManagedPublicationOperationRecord]
            Operation is active with exact normalized registration evidence.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/managed-publications/operations/{encode_path_param(operation_id)}/complete",
            method="POST",
            json={
                "marketplace_url": marketplace_url,
                "status": status,
                "provider_id": provider_id,
                "validated_offer_hash": validated_offer_hash,
                "validated_revision_hash": validated_revision_hash,
                "registered_at_epoch_seconds": registered_at_epoch_seconds,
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
                    ManagedPublicationOperationRecord,
                    parse_obj_as(
                        type_=ManagedPublicationOperationRecord,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def activate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RelayTransportActivationResponse]:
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
        AsyncHttpResponse[RelayTransportActivationResponse]
            Exact grant is durable and the endpoint is live.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/transports/relay/activate",
            method="POST",
            json={
                "service_id": service_id,
                "revision_hash": revision_hash,
                "activation_token": activation_token,
                "public_url": public_url,
                "relay_control_url": relay_control_url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RelayTransportActivationResponse,
                    parse_obj_as(
                        type_=RelayTransportActivationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def deactivate_exact_relay_transport_grant(
        self,
        *,
        service_id: str,
        revision_hash: str,
        activation_token: str,
        public_url: str,
        relay_control_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RelayTransportDeactivationResponse]:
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
        AsyncHttpResponse[RelayTransportDeactivationResponse]
            Grant is absent after this idempotent request.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/transports/relay/deactivate",
            method="POST",
            json={
                "service_id": service_id,
                "revision_hash": revision_hash,
                "activation_token": activation_token,
                "public_url": public_url,
                "relay_control_url": relay_control_url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RelayTransportDeactivationResponse,
                    parse_obj_as(
                        type_=RelayTransportDeactivationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def list_provider_publications(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationsResponse]:
        """
        Returns the provider-local activation state for services that have a verified immutable Publication Revision. Legacy offers without such a revision are not synthesized into this list.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProviderPublicationsResponse]
            Bounded lifecycle list.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/publications",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationsResponse,
                    parse_obj_as(
                        type_=ProviderPublicationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationResponse]:
        """
        Parameters
        ----------
        service_id : str
            Canonical publication service identifier, 1-128 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProviderPublicationResponse]
            Exact service lifecycle.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def list_provider_publication_revisions(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProviderPublicationRevisionsResponse]:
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
        AsyncHttpResponse[ProviderPublicationRevisionsResponse]
            Newest-first bounded immutable revision history.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/revisions",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationRevisionsResponse,
                    parse_obj_as(
                        type_=ProviderPublicationRevisionsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_provider_publication_revision(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationRevisionResponse]:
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
        AsyncHttpResponse[ProviderPublicationRevisionResponse]
            Verified stored revision.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/revisions/{encode_path_param(revision_hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationRevisionResponse,
                    parse_obj_as(
                        type_=ProviderPublicationRevisionResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def pause_exact_provider_publication_activation(
        self,
        service_id: str,
        revision_hash: str,
        *,
        activation_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProviderPublicationMutationResponse]:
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
        AsyncHttpResponse[ProviderPublicationMutationResponse]
            Current paused lifecycle. Retrying the same exact request is idempotent while the token still identifies current state.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/revisions/{encode_path_param(revision_hash)}/pause",
            method="POST",
            json={
                "activation_token": activation_token,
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
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 415:
                raise UnsupportedMediaTypeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def list_provider_publication_operations(
        self,
        service_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProviderPublicationOperationsResponse]:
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
        AsyncHttpResponse[ProviderPublicationOperationsResponse]
            Newest-first bounded operation records.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/logs",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationOperationsResponse,
                    parse_obj_as(
                        type_=ProviderPublicationOperationsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def pause_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationMutationResponse]:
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
        AsyncHttpResponse[ProviderPublicationMutationResponse]
            Current lifecycle after the pause operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/pause",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def resume_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationMutationResponse]:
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
        AsyncHttpResponse[ProviderPublicationMutationResponse]
            Current lifecycle after the resume operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/resume",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def unpublish_provider_publication(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationMutationResponse]:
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
        AsyncHttpResponse[ProviderPublicationMutationResponse]
            Current unpublished lifecycle; repeated calls are idempotent.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/unpublish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def rollback_provider_publication(
        self, service_id: str, revision_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderPublicationMutationResponse]:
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
        AsyncHttpResponse[ProviderPublicationMutationResponse]
            Active lifecycle with the exact target selected.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/publications/{encode_path_param(service_id)}/rollback/{encode_path_param(revision_hash)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderPublicationMutationResponse,
                    parse_obj_as(
                        type_=ProviderPublicationMutationResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 500:
                raise InternalServerError(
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
    ) -> AsyncHttpResponse[SignedPublicationCanaryResultV1]:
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
        AsyncHttpResponse[SignedPublicationCanaryResultV1]
            Fresh provider-signed external invocation evidence.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/publications/{encode_path_param(revision_hash_path_param)}/canary",
            method="POST",
            json={
                "schema_version": schema_version,
                "revision_hash": revision_hash,
                "offer_hash": offer_hash,
                "challenge": challenge,
                "input": input,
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
                    SignedPublicationCanaryResultV1,
                    parse_obj_as(
                        type_=SignedPublicationCanaryResultV1,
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
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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
