

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.bad_request_error import BadRequestError
from .errors.conflict_error import ConflictError
from .errors.forbidden_error import ForbiddenError
from .errors.internal_server_error import InternalServerError
from .errors.not_found_error import NotFoundError
from .errors.service_unavailable_error import ServiceUnavailableError
from .types.approval_resolve_request_resolution import ApprovalResolveRequestResolution
from .types.approval_result import ApprovalResult
from .types.decision_record import DecisionRecord
from .types.decision_result import DecisionResult
from .types.delegation import Delegation
from .types.evidence_export_result import EvidenceExportResult
from .types.evidence_page_result import EvidencePageResult
from .types.policy_status import PolicyStatus
from .types.problem_document import ProblemDocument
from .types.status_result import StatusResult
from .types.whoami_result import WhoamiResult
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_approval(
        self,
        approval_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApprovalResult]:
        """
        Parameters
        ----------
        approval_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApprovalResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            f"approvals/{encode_path_param(approval_ref)}",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "scope": scope,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApprovalResult,
                    parse_obj_as(
                        type_=ApprovalResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def resolve_approval(
        self,
        approval_ref_path_param: str,
        *,
        approval_ref: str,
        contract_generation: int,
        resolution: ApprovalResolveRequestResolution,
        scope: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApprovalResult]:
        """
        Parameters
        ----------
        approval_ref_path_param : str

        approval_ref : str

        contract_generation : int

        resolution : ApprovalResolveRequestResolution

        scope : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApprovalResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            f"approvals/{encode_path_param(approval_ref_path_param)}/resolution",
            method="POST",
            json={
                "approval_ref": approval_ref,
                "contract_generation": contract_generation,
                "reason": reason,
                "resolution": resolution,
                "scope": scope,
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
                    ApprovalResult,
                    parse_obj_as(
                        type_=ApprovalResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def ask_decision(
        self,
        *,
        capability: str,
        contract_generation: int,
        accept: typing.Optional[str] = None,
        arguments_digest: typing.Optional[str] = OMIT,
        correlation: typing.Optional[str] = OMIT,
        delegation: typing.Optional[Delegation] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DecisionResult]:
        """
        Parameters
        ----------
        capability : str

        contract_generation : int

        accept : typing.Optional[str]

        arguments_digest : typing.Optional[str]

        correlation : typing.Optional[str]

        delegation : typing.Optional[Delegation]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DecisionResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            "decisions",
            method="POST",
            json={
                "arguments_digest": arguments_digest,
                "capability": capability,
                "contract_generation": contract_generation,
                "correlation": correlation,
                "delegation": convert_and_respect_annotation_metadata(
                    object_=delegation, annotation=Delegation, direction="write"
                ),
                "scope": scope,
            },
            headers={
                "content-type": "application/json",
                "Accept": str(accept) if accept is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DecisionResult,
                    parse_obj_as(
                        type_=DecisionResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def read_decision(
        self,
        decision_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DecisionRecord]:
        """
        Parameters
        ----------
        decision_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DecisionRecord]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            f"decisions/{encode_path_param(decision_ref)}",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "scope": scope,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DecisionRecord,
                    parse_obj_as(
                        type_=DecisionRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def read_policy_status(
        self, *, contract_generation: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PolicyStatus]:
        """
        Parameters
        ----------
        contract_generation : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PolicyStatus]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            "policy/status",
            method="GET",
            params={
                "contract_generation": contract_generation,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PolicyStatus,
                    parse_obj_as(
                        type_=PolicyStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def read_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EvidencePageResult]:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EvidencePageResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            f"scopes/{encode_path_param(scope)}/evidence",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "from_sequence": from_sequence,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvidencePageResult,
                    parse_obj_as(
                        type_=EvidencePageResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def export_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        to_sequence: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EvidenceExportResult]:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        to_sequence : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EvidenceExportResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            f"scopes/{encode_path_param(scope)}/evidence/export",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "from_sequence": from_sequence,
                "to_sequence": to_sequence,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvidenceExportResult,
                    parse_obj_as(
                        type_=EvidenceExportResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def read_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[StatusResult]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StatusResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            "status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatusResult,
                    parse_obj_as(
                        type_=StatusResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    def read_whoami(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[WhoamiResult]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WhoamiResult]
            Answered
        """
        _response = self._client_wrapper.httpx_client.request(
            "whoami",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoamiResult,
                    parse_obj_as(
                        type_=WhoamiResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_approval(
        self,
        approval_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApprovalResult]:
        """
        Parameters
        ----------
        approval_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApprovalResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"approvals/{encode_path_param(approval_ref)}",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "scope": scope,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApprovalResult,
                    parse_obj_as(
                        type_=ApprovalResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def resolve_approval(
        self,
        approval_ref_path_param: str,
        *,
        approval_ref: str,
        contract_generation: int,
        resolution: ApprovalResolveRequestResolution,
        scope: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApprovalResult]:
        """
        Parameters
        ----------
        approval_ref_path_param : str

        approval_ref : str

        contract_generation : int

        resolution : ApprovalResolveRequestResolution

        scope : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApprovalResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"approvals/{encode_path_param(approval_ref_path_param)}/resolution",
            method="POST",
            json={
                "approval_ref": approval_ref,
                "contract_generation": contract_generation,
                "reason": reason,
                "resolution": resolution,
                "scope": scope,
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
                    ApprovalResult,
                    parse_obj_as(
                        type_=ApprovalResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def ask_decision(
        self,
        *,
        capability: str,
        contract_generation: int,
        accept: typing.Optional[str] = None,
        arguments_digest: typing.Optional[str] = OMIT,
        correlation: typing.Optional[str] = OMIT,
        delegation: typing.Optional[Delegation] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DecisionResult]:
        """
        Parameters
        ----------
        capability : str

        contract_generation : int

        accept : typing.Optional[str]

        arguments_digest : typing.Optional[str]

        correlation : typing.Optional[str]

        delegation : typing.Optional[Delegation]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DecisionResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            "decisions",
            method="POST",
            json={
                "arguments_digest": arguments_digest,
                "capability": capability,
                "contract_generation": contract_generation,
                "correlation": correlation,
                "delegation": convert_and_respect_annotation_metadata(
                    object_=delegation, annotation=Delegation, direction="write"
                ),
                "scope": scope,
            },
            headers={
                "content-type": "application/json",
                "Accept": str(accept) if accept is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DecisionResult,
                    parse_obj_as(
                        type_=DecisionResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def read_decision(
        self,
        decision_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DecisionRecord]:
        """
        Parameters
        ----------
        decision_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DecisionRecord]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"decisions/{encode_path_param(decision_ref)}",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "scope": scope,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DecisionRecord,
                    parse_obj_as(
                        type_=DecisionRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def read_policy_status(
        self, *, contract_generation: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PolicyStatus]:
        """
        Parameters
        ----------
        contract_generation : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PolicyStatus]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            "policy/status",
            method="GET",
            params={
                "contract_generation": contract_generation,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PolicyStatus,
                    parse_obj_as(
                        type_=PolicyStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def read_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EvidencePageResult]:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EvidencePageResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scopes/{encode_path_param(scope)}/evidence",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "from_sequence": from_sequence,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvidencePageResult,
                    parse_obj_as(
                        type_=EvidencePageResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def export_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        to_sequence: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EvidenceExportResult]:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        to_sequence : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EvidenceExportResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scopes/{encode_path_param(scope)}/evidence/export",
            method="GET",
            params={
                "contract_generation": contract_generation,
                "from_sequence": from_sequence,
                "to_sequence": to_sequence,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvidenceExportResult,
                    parse_obj_as(
                        type_=EvidenceExportResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def read_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[StatusResult]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StatusResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            "status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatusResult,
                    parse_obj_as(
                        type_=StatusResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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

    async def read_whoami(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WhoamiResult]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WhoamiResult]
            Answered
        """
        _response = await self._client_wrapper.httpx_client.request(
            "whoami",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoamiResult,
                    parse_obj_as(
                        type_=WhoamiResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDocument,
                        parse_obj_as(
                            type_=ProblemDocument,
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
