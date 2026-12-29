

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.referral_v1get_my_referral_code_response import ReferralV1GetMyReferralCodeResponse
from ..types.referral_v1get_my_referral_stats_response import ReferralV1GetMyReferralStatsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawReferralserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getmyreferralcode(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReferralV1GetMyReferralCodeResponse]:
        """
        Get the current player's referral code, generating one on first call.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReferralV1GetMyReferralCodeResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/referral/my-code",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReferralV1GetMyReferralCodeResponse,
                    parse_obj_as(
                        type_=ReferralV1GetMyReferralCodeResponse,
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

    def getmyreferralstats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReferralV1GetMyReferralStatsResponse]:
        """
        Get referral stats for the current player (how many people they referred, coins earned).

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReferralV1GetMyReferralStatsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/referral/my-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReferralV1GetMyReferralStatsResponse,
                    parse_obj_as(
                        type_=ReferralV1GetMyReferralStatsResponse,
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

    def usereferralcode(
        self, *, code: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Apply a referral code to the current player.

         Called once after first login; the frontend extracts the code from a ?ref= URL parameter.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - NOT_FOUND (404): code does not exist
           - FAILED_PRECONDITION (409): code already used by this player, or attempting to use own code
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/referral/use",
            method="POST",
            json={
                "code": code,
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
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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


class AsyncRawReferralserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getmyreferralcode(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReferralV1GetMyReferralCodeResponse]:
        """
        Get the current player's referral code, generating one on first call.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReferralV1GetMyReferralCodeResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/referral/my-code",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReferralV1GetMyReferralCodeResponse,
                    parse_obj_as(
                        type_=ReferralV1GetMyReferralCodeResponse,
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

    async def getmyreferralstats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReferralV1GetMyReferralStatsResponse]:
        """
        Get referral stats for the current player (how many people they referred, coins earned).

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReferralV1GetMyReferralStatsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/referral/my-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReferralV1GetMyReferralStatsResponse,
                    parse_obj_as(
                        type_=ReferralV1GetMyReferralStatsResponse,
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

    async def usereferralcode(
        self, *, code: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Apply a referral code to the current player.

         Called once after first login; the frontend extracts the code from a ?ref= URL parameter.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - NOT_FOUND (404): code does not exist
           - FAILED_PRECONDITION (409): code already used by this player, or attempting to use own code
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/referral/use",
            method="POST",
            json={
                "code": code,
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
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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
