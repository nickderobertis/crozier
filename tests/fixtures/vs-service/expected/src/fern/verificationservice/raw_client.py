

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
from ..types.verification_v1answer import VerificationV1Answer
from ..types.verification_v1approve_response import VerificationV1ApproveResponse
from ..types.verification_v1details_response import VerificationV1DetailsResponse
from ..types.verification_v1list_response import VerificationV1ListResponse
from ..types.verification_v1reject_response import VerificationV1RejectResponse
from ..types.verification_v1submit_response import VerificationV1SubmitResponse
from ..types.verification_v1verify_status_response import VerificationV1VerifyStatusResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawVerificationserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def verifystatusbyname(
        self, user_game_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerificationV1VerifyStatusResponse]:
        """
        Get verification status for a user by in-game name.

         Errors:
           - NOT_FOUND (404): user with given game name not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_game_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1VerifyStatusResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/user/verify/{encode_path_param(user_game_name)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1VerifyStatusResponse,
                    parse_obj_as(
                        type_=VerificationV1VerifyStatusResponse,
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

    def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerificationV1VerifyStatusResponse]:
        """
        Get verification status for a user by ID.

         Errors:
           - NOT_FOUND (404): verification request not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1VerifyStatusResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/verification:status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1VerifyStatusResponse,
                    parse_obj_as(
                        type_=VerificationV1VerifyStatusResponse,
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

    def submit(
        self,
        *,
        user_name: str,
        user_game_name: str,
        contacts: str,
        answers: typing.Sequence[VerificationV1Answer],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VerificationV1SubmitResponse]:
        """
        Submit a verification request for the authenticated user.

         If a previous request exists and is re-submittable, it will be updated.

         Errors:
           - FAILED_PRECONDITION (400): verification is pending or already approved/verified
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_name : str

        user_game_name : str

        contacts : str

        answers : typing.Sequence[VerificationV1Answer]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1SubmitResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/verification",
            method="POST",
            json={
                "user_name": user_name,
                "user_game_name": user_game_name,
                "contacts": contacts,
                "answers": convert_and_respect_annotation_metadata(
                    object_=answers, annotation=typing.Sequence[VerificationV1Answer], direction="write"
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
                    VerificationV1SubmitResponse,
                    parse_obj_as(
                        type_=VerificationV1SubmitResponse,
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

    def details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerificationV1DetailsResponse]:
        """
        Get verification details for the authenticated user.

         Possible statuses: pending, approved, rejected, verified.

         Errors:
           - NOT_FOUND (404): no verification request found for user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1DetailsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/verification/details",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1DetailsResponse,
                    parse_obj_as(
                        type_=VerificationV1DetailsResponse,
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

    def approve(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerificationV1ApproveResponse]:
        """
        Approve a user's verification request. Requires admin privileges.

         Grants the "player" role to the user in SSO.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1ApproveResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/verification/{encode_path_param(user_id)}/approve",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1ApproveResponse,
                    parse_obj_as(
                        type_=VerificationV1ApproveResponse,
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

    def reject(
        self,
        user_id: str,
        *,
        rejection_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VerificationV1RejectResponse]:
        """
        Reject a user's verification request. Requires admin privileges.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        rejection_reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1RejectResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/verification/{encode_path_param(user_id)}/reject",
            method="POST",
            json={
                "rejection_reason": rejection_reason,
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
                    VerificationV1RejectResponse,
                    parse_obj_as(
                        type_=VerificationV1RejectResponse,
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

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerificationV1ListResponse]:
        """
        List all pending verification requests. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationV1ListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/verifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1ListResponse,
                    parse_obj_as(
                        type_=VerificationV1ListResponse,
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


class AsyncRawVerificationserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def verifystatusbyname(
        self, user_game_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerificationV1VerifyStatusResponse]:
        """
        Get verification status for a user by in-game name.

         Errors:
           - NOT_FOUND (404): user with given game name not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_game_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1VerifyStatusResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/user/verify/{encode_path_param(user_game_name)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1VerifyStatusResponse,
                    parse_obj_as(
                        type_=VerificationV1VerifyStatusResponse,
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

    async def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerificationV1VerifyStatusResponse]:
        """
        Get verification status for a user by ID.

         Errors:
           - NOT_FOUND (404): verification request not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1VerifyStatusResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/verification:status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1VerifyStatusResponse,
                    parse_obj_as(
                        type_=VerificationV1VerifyStatusResponse,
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

    async def submit(
        self,
        *,
        user_name: str,
        user_game_name: str,
        contacts: str,
        answers: typing.Sequence[VerificationV1Answer],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VerificationV1SubmitResponse]:
        """
        Submit a verification request for the authenticated user.

         If a previous request exists and is re-submittable, it will be updated.

         Errors:
           - FAILED_PRECONDITION (400): verification is pending or already approved/verified
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_name : str

        user_game_name : str

        contacts : str

        answers : typing.Sequence[VerificationV1Answer]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1SubmitResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/verification",
            method="POST",
            json={
                "user_name": user_name,
                "user_game_name": user_game_name,
                "contacts": contacts,
                "answers": convert_and_respect_annotation_metadata(
                    object_=answers, annotation=typing.Sequence[VerificationV1Answer], direction="write"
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
                    VerificationV1SubmitResponse,
                    parse_obj_as(
                        type_=VerificationV1SubmitResponse,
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

    async def details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerificationV1DetailsResponse]:
        """
        Get verification details for the authenticated user.

         Possible statuses: pending, approved, rejected, verified.

         Errors:
           - NOT_FOUND (404): no verification request found for user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1DetailsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/verification/details",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1DetailsResponse,
                    parse_obj_as(
                        type_=VerificationV1DetailsResponse,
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

    async def approve(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerificationV1ApproveResponse]:
        """
        Approve a user's verification request. Requires admin privileges.

         Grants the "player" role to the user in SSO.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1ApproveResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/verification/{encode_path_param(user_id)}/approve",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1ApproveResponse,
                    parse_obj_as(
                        type_=VerificationV1ApproveResponse,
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

    async def reject(
        self,
        user_id: str,
        *,
        rejection_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VerificationV1RejectResponse]:
        """
        Reject a user's verification request. Requires admin privileges.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        rejection_reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1RejectResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/verification/{encode_path_param(user_id)}/reject",
            method="POST",
            json={
                "rejection_reason": rejection_reason,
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
                    VerificationV1RejectResponse,
                    parse_obj_as(
                        type_=VerificationV1RejectResponse,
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

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerificationV1ListResponse]:
        """
        List all pending verification requests. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationV1ListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/verifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationV1ListResponse,
                    parse_obj_as(
                        type_=VerificationV1ListResponse,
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
