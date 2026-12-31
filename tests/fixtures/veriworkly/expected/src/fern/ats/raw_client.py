

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.request_timeout_error import RequestTimeoutError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.ats_analyze_response import AtsAnalyzeResponse
from ..types.ats_check_response import AtsCheckResponse
from ..types.ats_convert_resume_response import AtsConvertResumeResponse
from ..types.ats_extract_response import AtsExtractResponse
from ..types.ats_layout_signals import AtsLayoutSignals
from ..types.ats_quota_response import AtsQuotaResponse
from ..types.error_response import ErrorResponse
from .types.ats_analyze_request_resume import AtsAnalyzeRequestResume
from .types.ats_check_request_resume import AtsCheckRequestResume
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAtsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_ats_quota(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AtsQuotaResponse]:
        """
        Returns the caller's current ATS scan quota status. This endpoint works for anonymous
        callers too (quota is keyed by a hashed IP when unauthenticated).

        There is a single shared scan-quota bucket for both the deterministic `/ats/check` scan and
        the AI-powered `/ats/analyze` deep analysis — they are **not** two separate quotas. Limits:

        - Anonymous: 1 scan / 48 hours
        - Free logged-in: 2 scans / 24 hours
        - Subscriber (active AI Credits or Bundle plan): 300 scans / billing period

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsQuotaResponse]
            Quota fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ats/quota",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsQuotaResponse,
                    parse_obj_as(
                        type_=AtsQuotaResponse,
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

    def extract_ats_resume_text(
        self, *, resume: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AtsExtractResponse]:
        """
        Extracts plain text from an uploaded resume file (PDF, DOCX, TXT, Markdown, or JSON, max 5MB)
        for use as the `resume` field on `/ats/check` or `/ats/analyze`. Does not consume ATS scan
        quota — only the check/analyze endpoints do.

        Parameters
        ----------
        resume : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsExtractResponse]
            Text extracted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ats/extract",
            method="POST",
            data={},
            files={
                "resume": resume,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsExtractResponse,
                    parse_obj_as(
                        type_=AtsExtractResponse,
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
            if _response.status_code == 408:
                raise RequestTimeoutError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def check_ats_resume(
        self,
        *,
        resume: AtsCheckRequestResume,
        job_description: typing.Optional[str] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AtsCheckResponse]:
        """
        Runs the free, rule-based ATS readiness scan — no AI call is made. Works for anonymous
        callers. Consumes one unit from the shared ATS scan quota (see `GET /ats/quota`).

        Parameters
        ----------
        resume : AtsCheckRequestResume
            Resume text, or a JSON Resume-shaped object. Either is accepted.

        job_description : typing.Optional[str]
            Optional plain-text job description to compute a jobMatchScore against.

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsCheckResponse]
            Scan completed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ats/check",
            method="POST",
            json={
                "resume": convert_and_respect_annotation_metadata(
                    object_=resume, annotation=AtsCheckRequestResume, direction="write"
                ),
                "jobDescription": job_description,
                "layout": convert_and_respect_annotation_metadata(
                    object_=layout, annotation=AtsLayoutSignals, direction="write"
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
                    AtsCheckResponse,
                    parse_obj_as(
                        type_=AtsCheckResponse,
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
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    def analyze_ats_resume(
        self,
        *,
        resume: AtsAnalyzeRequestResume,
        request_id: str,
        job_description: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        fetch_job_url: typing.Optional[bool] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AtsAnalyzeResponse]:
        """
        Runs the deterministic scan plus an AI deep-analysis pass on top of it (explanation, missing
        evidence, keyword opportunities, prioritized fixes). Requires authentication. Consumes one
        unit from the same shared ATS scan quota as `/ats/check` — this is not a second, separate
        quota. Requires the `ai:write` API key scope when called with an API key.

        Optionally fetches a job description from a URL instead of requiring pasted text
        (`fetchJobUrl: true` + `jobUrl`). The fetch is SSRF-hardened: HTTPS-only on the standard port,
        rejects localhost/private/link-local addresses, resolves DNS once and pins that IP for the
        whole request (including redirects), and caps redirects to 3, response size to 2MB, and the
        request timeout to 8 seconds.

        Parameters
        ----------
        resume : AtsAnalyzeRequestResume

        request_id : str
            Client-generated idempotency key for the underlying AI credit reservation.

        job_description : typing.Optional[str]

        job_url : typing.Optional[str]
            Required when fetchJobUrl is true. Fetched server-side through an SSRF-hardened HTTPS-only fetcher (blocks localhost/private/link-local IPs, pins the resolved IP for the whole request, caps redirects to 3, response size to 2MB, and timeout to 8s).

        fetch_job_url : typing.Optional[bool]

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsAnalyzeResponse]
            Analysis completed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ats/analyze",
            method="POST",
            json={
                "resume": convert_and_respect_annotation_metadata(
                    object_=resume, annotation=AtsAnalyzeRequestResume, direction="write"
                ),
                "jobDescription": job_description,
                "jobUrl": job_url,
                "fetchJobUrl": fetch_job_url,
                "requestId": request_id,
                "layout": convert_and_respect_annotation_metadata(
                    object_=layout, annotation=AtsLayoutSignals, direction="write"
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
                    AtsAnalyzeResponse,
                    parse_obj_as(
                        type_=AtsAnalyzeResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def convert_ats_resume(
        self, *, resume: str, request_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AtsConvertResumeResponse]:
        """
        Uses AI to convert raw resume text into structured JSON Resume-shaped fields. Requires an
        active AI Credits or Bundle entitlement, and spends credits independently of the shared ATS
        scan quota above. Requires the `ai:write` API key scope when called with an API key.

        Parameters
        ----------
        resume : str
            Raw resume text to convert into structured JSON Resume fields.

        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsConvertResumeResponse]
            Resume converted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ats/convert-resume",
            method="POST",
            json={
                "resume": resume,
                "requestId": request_id,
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
                    AtsConvertResumeResponse,
                    parse_obj_as(
                        type_=AtsConvertResumeResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawAtsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_ats_quota(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AtsQuotaResponse]:
        """
        Returns the caller's current ATS scan quota status. This endpoint works for anonymous
        callers too (quota is keyed by a hashed IP when unauthenticated).

        There is a single shared scan-quota bucket for both the deterministic `/ats/check` scan and
        the AI-powered `/ats/analyze` deep analysis — they are **not** two separate quotas. Limits:

        - Anonymous: 1 scan / 48 hours
        - Free logged-in: 2 scans / 24 hours
        - Subscriber (active AI Credits or Bundle plan): 300 scans / billing period

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsQuotaResponse]
            Quota fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ats/quota",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsQuotaResponse,
                    parse_obj_as(
                        type_=AtsQuotaResponse,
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

    async def extract_ats_resume_text(
        self, *, resume: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AtsExtractResponse]:
        """
        Extracts plain text from an uploaded resume file (PDF, DOCX, TXT, Markdown, or JSON, max 5MB)
        for use as the `resume` field on `/ats/check` or `/ats/analyze`. Does not consume ATS scan
        quota — only the check/analyze endpoints do.

        Parameters
        ----------
        resume : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsExtractResponse]
            Text extracted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ats/extract",
            method="POST",
            data={},
            files={
                "resume": resume,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsExtractResponse,
                    parse_obj_as(
                        type_=AtsExtractResponse,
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
            if _response.status_code == 408:
                raise RequestTimeoutError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def check_ats_resume(
        self,
        *,
        resume: AtsCheckRequestResume,
        job_description: typing.Optional[str] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AtsCheckResponse]:
        """
        Runs the free, rule-based ATS readiness scan — no AI call is made. Works for anonymous
        callers. Consumes one unit from the shared ATS scan quota (see `GET /ats/quota`).

        Parameters
        ----------
        resume : AtsCheckRequestResume
            Resume text, or a JSON Resume-shaped object. Either is accepted.

        job_description : typing.Optional[str]
            Optional plain-text job description to compute a jobMatchScore against.

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsCheckResponse]
            Scan completed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ats/check",
            method="POST",
            json={
                "resume": convert_and_respect_annotation_metadata(
                    object_=resume, annotation=AtsCheckRequestResume, direction="write"
                ),
                "jobDescription": job_description,
                "layout": convert_and_respect_annotation_metadata(
                    object_=layout, annotation=AtsLayoutSignals, direction="write"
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
                    AtsCheckResponse,
                    parse_obj_as(
                        type_=AtsCheckResponse,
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
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    async def analyze_ats_resume(
        self,
        *,
        resume: AtsAnalyzeRequestResume,
        request_id: str,
        job_description: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        fetch_job_url: typing.Optional[bool] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AtsAnalyzeResponse]:
        """
        Runs the deterministic scan plus an AI deep-analysis pass on top of it (explanation, missing
        evidence, keyword opportunities, prioritized fixes). Requires authentication. Consumes one
        unit from the same shared ATS scan quota as `/ats/check` — this is not a second, separate
        quota. Requires the `ai:write` API key scope when called with an API key.

        Optionally fetches a job description from a URL instead of requiring pasted text
        (`fetchJobUrl: true` + `jobUrl`). The fetch is SSRF-hardened: HTTPS-only on the standard port,
        rejects localhost/private/link-local addresses, resolves DNS once and pins that IP for the
        whole request (including redirects), and caps redirects to 3, response size to 2MB, and the
        request timeout to 8 seconds.

        Parameters
        ----------
        resume : AtsAnalyzeRequestResume

        request_id : str
            Client-generated idempotency key for the underlying AI credit reservation.

        job_description : typing.Optional[str]

        job_url : typing.Optional[str]
            Required when fetchJobUrl is true. Fetched server-side through an SSRF-hardened HTTPS-only fetcher (blocks localhost/private/link-local IPs, pins the resolved IP for the whole request, caps redirects to 3, response size to 2MB, and timeout to 8s).

        fetch_job_url : typing.Optional[bool]

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsAnalyzeResponse]
            Analysis completed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ats/analyze",
            method="POST",
            json={
                "resume": convert_and_respect_annotation_metadata(
                    object_=resume, annotation=AtsAnalyzeRequestResume, direction="write"
                ),
                "jobDescription": job_description,
                "jobUrl": job_url,
                "fetchJobUrl": fetch_job_url,
                "requestId": request_id,
                "layout": convert_and_respect_annotation_metadata(
                    object_=layout, annotation=AtsLayoutSignals, direction="write"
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
                    AtsAnalyzeResponse,
                    parse_obj_as(
                        type_=AtsAnalyzeResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def convert_ats_resume(
        self, *, resume: str, request_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AtsConvertResumeResponse]:
        """
        Uses AI to convert raw resume text into structured JSON Resume-shaped fields. Requires an
        active AI Credits or Bundle entitlement, and spends credits independently of the shared ATS
        scan quota above. Requires the `ai:write` API key scope when called with an API key.

        Parameters
        ----------
        resume : str
            Raw resume text to convert into structured JSON Resume fields.

        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsConvertResumeResponse]
            Resume converted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ats/convert-resume",
            method="POST",
            json={
                "resume": resume,
                "requestId": request_id,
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
                    AtsConvertResumeResponse,
                    parse_obj_as(
                        type_=AtsConvertResumeResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
