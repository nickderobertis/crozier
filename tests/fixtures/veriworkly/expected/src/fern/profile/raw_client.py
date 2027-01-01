

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.master_profile_content import MasterProfileContent
from ..types.master_profile_response import MasterProfileResponse
from ..types.master_profile_update_response import MasterProfileUpdateResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_master_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MasterProfileResponse]:
        """
        Retrieves the authenticated user's master profile along with an account summary. Requires the
        `resume:read` scope when called with an API key.

        When the user has never saved a profile, this still returns `200` with a placeholder whose
        `id` is an empty string and whose `content` is `{}` — it does not return `404`. Cached for
        1 hour and invalidated on write.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MasterProfileResponse]
            Master profile fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/profiles/master",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MasterProfileResponse,
                    parse_obj_as(
                        type_=MasterProfileResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_master_profile(
        self,
        *,
        profile: MasterProfileContent,
        expected_updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MasterProfileUpdateResponse]:
        """
        Replaces the authenticated user's master profile. Requires the `resume:write` scope when
        called with an API key.

        **This is a full replacement, not a patch.** `profile` is validated strictly: every property
        of `MasterProfileContent` must be present, and any key not in the schema is rejected. Send
        empty arrays for sections you have no data for. Read the profile first, modify the object you
        got back, and send the whole thing.

        Pass the `updatedAt` you last read as `expectedUpdatedAt` for optimistic concurrency; omit it
        only when creating the profile for the first time. The example below is a complete minimal
        payload that validates.

        Parameters
        ----------
        profile : MasterProfileContent

        expected_updated_at : typing.Optional[dt.datetime]
            Pass the `updatedAt` value from your last read. Omit only when creating the profile for the first time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MasterProfileUpdateResponse]
            Master profile updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/profiles/master",
            method="PUT",
            json={
                "expectedUpdatedAt": expected_updated_at,
                "profile": convert_and_respect_annotation_metadata(
                    object_=profile, annotation=MasterProfileContent, direction="write"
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
                    MasterProfileUpdateResponse,
                    parse_obj_as(
                        type_=MasterProfileUpdateResponse,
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
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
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


class AsyncRawProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_master_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MasterProfileResponse]:
        """
        Retrieves the authenticated user's master profile along with an account summary. Requires the
        `resume:read` scope when called with an API key.

        When the user has never saved a profile, this still returns `200` with a placeholder whose
        `id` is an empty string and whose `content` is `{}` — it does not return `404`. Cached for
        1 hour and invalidated on write.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MasterProfileResponse]
            Master profile fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/profiles/master",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MasterProfileResponse,
                    parse_obj_as(
                        type_=MasterProfileResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_master_profile(
        self,
        *,
        profile: MasterProfileContent,
        expected_updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MasterProfileUpdateResponse]:
        """
        Replaces the authenticated user's master profile. Requires the `resume:write` scope when
        called with an API key.

        **This is a full replacement, not a patch.** `profile` is validated strictly: every property
        of `MasterProfileContent` must be present, and any key not in the schema is rejected. Send
        empty arrays for sections you have no data for. Read the profile first, modify the object you
        got back, and send the whole thing.

        Pass the `updatedAt` you last read as `expectedUpdatedAt` for optimistic concurrency; omit it
        only when creating the profile for the first time. The example below is a complete minimal
        payload that validates.

        Parameters
        ----------
        profile : MasterProfileContent

        expected_updated_at : typing.Optional[dt.datetime]
            Pass the `updatedAt` value from your last read. Omit only when creating the profile for the first time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MasterProfileUpdateResponse]
            Master profile updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/profiles/master",
            method="PUT",
            json={
                "expectedUpdatedAt": expected_updated_at,
                "profile": convert_and_respect_annotation_metadata(
                    object_=profile, annotation=MasterProfileContent, direction="write"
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
                    MasterProfileUpdateResponse,
                    parse_obj_as(
                        type_=MasterProfileUpdateResponse,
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
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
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
