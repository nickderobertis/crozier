

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.ats_candidate import AtsCandidate
from .types.post_v1ats_candidates_request_source import PostV1AtsCandidatesRequestSource
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAtsCandidatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_candidates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AtsCandidate]]:
        """
        Fetch candidates data from Factorial. When using administrator-level API Credentials, all candidates associated with a company will be returned. When using non-admin level API credentials, only candidates that applied to a job for which the user is a hiring manager will be returned.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AtsCandidate]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/ats/candidates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AtsCandidate],
                    parse_obj_as(
                        type_=typing.List[AtsCandidate],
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

    def create_a_candidate(
        self,
        *,
        first_name: str,
        last_name: str,
        email: str,
        source: typing.Optional[PostV1AtsCandidatesRequestSource] = OMIT,
        medium: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AtsCandidate]:
        """
        Create candidates related to a particular company in an ATS

        Parameters
        ----------
        first_name : str

        last_name : str

        email : str

        source : typing.Optional[PostV1AtsCandidatesRequestSource]

        medium : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsCandidate]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/ats/candidates",
            method="POST",
            json={
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "source": source,
                "medium": medium,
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
                    AtsCandidate,
                    parse_obj_as(
                        type_=AtsCandidate,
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

    def update_candidate(
        self,
        id: str,
        *,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        talent_pool: typing.Optional[bool] = OMIT,
        consent_to_talent_pool: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AtsCandidate]:
        """
        Update ATS Candidates data

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        email : typing.Optional[str]

        talent_pool : typing.Optional[bool]

        consent_to_talent_pool : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsCandidate]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/ats/candidates/{encode_path_param(id)}",
            method="PUT",
            json={
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "talent_pool": talent_pool,
                "consent_to_talent_pool": consent_to_talent_pool,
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
                    AtsCandidate,
                    parse_obj_as(
                        type_=AtsCandidate,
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

    def delete_a_candidate(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AtsCandidate]:
        """
        Deletes an existing candidate

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsCandidate]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/ats/candidates/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsCandidate,
                    parse_obj_as(
                        type_=AtsCandidate,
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


class AsyncRawAtsCandidatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_candidates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AtsCandidate]]:
        """
        Fetch candidates data from Factorial. When using administrator-level API Credentials, all candidates associated with a company will be returned. When using non-admin level API credentials, only candidates that applied to a job for which the user is a hiring manager will be returned.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AtsCandidate]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/ats/candidates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AtsCandidate],
                    parse_obj_as(
                        type_=typing.List[AtsCandidate],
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

    async def create_a_candidate(
        self,
        *,
        first_name: str,
        last_name: str,
        email: str,
        source: typing.Optional[PostV1AtsCandidatesRequestSource] = OMIT,
        medium: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AtsCandidate]:
        """
        Create candidates related to a particular company in an ATS

        Parameters
        ----------
        first_name : str

        last_name : str

        email : str

        source : typing.Optional[PostV1AtsCandidatesRequestSource]

        medium : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsCandidate]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/ats/candidates",
            method="POST",
            json={
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "source": source,
                "medium": medium,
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
                    AtsCandidate,
                    parse_obj_as(
                        type_=AtsCandidate,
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

    async def update_candidate(
        self,
        id: str,
        *,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        talent_pool: typing.Optional[bool] = OMIT,
        consent_to_talent_pool: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AtsCandidate]:
        """
        Update ATS Candidates data

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        email : typing.Optional[str]

        talent_pool : typing.Optional[bool]

        consent_to_talent_pool : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsCandidate]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/ats/candidates/{encode_path_param(id)}",
            method="PUT",
            json={
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "talent_pool": talent_pool,
                "consent_to_talent_pool": consent_to_talent_pool,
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
                    AtsCandidate,
                    parse_obj_as(
                        type_=AtsCandidate,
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

    async def delete_a_candidate(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AtsCandidate]:
        """
        Deletes an existing candidate

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsCandidate]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/ats/candidates/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsCandidate,
                    parse_obj_as(
                        type_=AtsCandidate,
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
