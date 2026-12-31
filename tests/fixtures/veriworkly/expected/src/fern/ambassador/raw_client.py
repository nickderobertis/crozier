

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.ambassador_application_response import AmbassadorApplicationResponse
from ..types.ambassador_status_response import AmbassadorStatusResponse
from ..types.error_response import ErrorResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAmbassadorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_ambassador_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AmbassadorStatusResponse]:
        """
        Returns the caller's current ambassador application status. This is intentionally a small
        surface today — application intake and status are the only things live. There is no
        points/rewards/redemption API yet; that system has not been built.

        Gated behind a feature flag (`config.growth.ambassadorProgramEnabled`) that defaults off in
        production until explicitly enabled — every route in this group returns `503` while the flag
        is off. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AmbassadorStatusResponse]
            Status fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ambassador/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AmbassadorStatusResponse,
                    parse_obj_as(
                        type_=AmbassadorStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def apply_for_ambassador(
        self,
        *,
        college_name: str,
        graduation_year: str,
        why_join: str,
        superpower: str,
        fun_fact: str,
        vibe_check: typing.Optional[str] = OMIT,
        social_handle: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AmbassadorApplicationResponse]:
        """
        Submits (or resubmits, once previously rejected) a campus ambassador application. Rejects a
        duplicate application from a user who already has one pending review, and rejects existing
        ambassadors from re-applying. `graduationYear` is validated as a real 4-digit year on both the
        client and the server. Session-authenticated only.

        Parameters
        ----------
        college_name : str

        graduation_year : str
            A real 4-digit year, validated both client- and server-side.

        why_join : str

        superpower : str

        fun_fact : str

        vibe_check : typing.Optional[str]

        social_handle : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AmbassadorApplicationResponse]
            Application submitted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ambassador/apply",
            method="POST",
            json={
                "collegeName": college_name,
                "graduationYear": graduation_year,
                "whyJoin": why_join,
                "superpower": superpower,
                "funFact": fun_fact,
                "vibeCheck": vibe_check,
                "socialHandle": social_handle,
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
                    AmbassadorApplicationResponse,
                    parse_obj_as(
                        type_=AmbassadorApplicationResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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


class AsyncRawAmbassadorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_ambassador_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AmbassadorStatusResponse]:
        """
        Returns the caller's current ambassador application status. This is intentionally a small
        surface today — application intake and status are the only things live. There is no
        points/rewards/redemption API yet; that system has not been built.

        Gated behind a feature flag (`config.growth.ambassadorProgramEnabled`) that defaults off in
        production until explicitly enabled — every route in this group returns `503` while the flag
        is off. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AmbassadorStatusResponse]
            Status fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ambassador/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AmbassadorStatusResponse,
                    parse_obj_as(
                        type_=AmbassadorStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def apply_for_ambassador(
        self,
        *,
        college_name: str,
        graduation_year: str,
        why_join: str,
        superpower: str,
        fun_fact: str,
        vibe_check: typing.Optional[str] = OMIT,
        social_handle: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AmbassadorApplicationResponse]:
        """
        Submits (or resubmits, once previously rejected) a campus ambassador application. Rejects a
        duplicate application from a user who already has one pending review, and rejects existing
        ambassadors from re-applying. `graduationYear` is validated as a real 4-digit year on both the
        client and the server. Session-authenticated only.

        Parameters
        ----------
        college_name : str

        graduation_year : str
            A real 4-digit year, validated both client- and server-side.

        why_join : str

        superpower : str

        fun_fact : str

        vibe_check : typing.Optional[str]

        social_handle : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AmbassadorApplicationResponse]
            Application submitted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ambassador/apply",
            method="POST",
            json={
                "collegeName": college_name,
                "graduationYear": graduation_year,
                "whyJoin": why_join,
                "superpower": superpower,
                "funFact": fun_fact,
                "vibeCheck": vibe_check,
                "socialHandle": social_handle,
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
                    AmbassadorApplicationResponse,
                    parse_obj_as(
                        type_=AmbassadorApplicationResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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
