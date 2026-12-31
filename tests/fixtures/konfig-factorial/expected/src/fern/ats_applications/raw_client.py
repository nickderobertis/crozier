

import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.ats_application import AtsApplication
from .types.post_v1ats_applications_request_answers_item import PostV1AtsApplicationsRequestAnswersItem
from .types.post_v1ats_applications_request_source import PostV1AtsApplicationsRequestSource
from .types.put_v1ats_applications_id_request_disqualified_reason import PutV1AtsApplicationsIdRequestDisqualifiedReason
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAtsApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def creates_an_application(
        self,
        *,
        ats_job_posting_id: int,
        source: PostV1AtsApplicationsRequestSource,
        medium: typing.Optional[str] = OMIT,
        ats_candidate_id: typing.Optional[int] = OMIT,
        cover_letter: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        cv: typing.Optional[core.File] = OMIT,
        photo: typing.Optional[core.File] = OMIT,
        answers: typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AtsApplication]:
        """
        This endpoint allows a consumer to create and store Ats Applications in Factorial

        Parameters
        ----------
        ats_job_posting_id : int

        source : PostV1AtsApplicationsRequestSource

        medium : typing.Optional[str]

        ats_candidate_id : typing.Optional[int]

        cover_letter : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        cv : typing.Optional[core.File]
            See core.File for more documentation

        photo : typing.Optional[core.File]
            See core.File for more documentation

        answers : typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsApplication]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/ats/applications",
            method="POST",
            data={
                "ats_job_posting_id": ats_job_posting_id,
                "source": source,
                "medium": medium,
                "ats_candidate_id": ats_candidate_id,
                "cover_letter": cover_letter,
                "first_name": first_name,
                "last_name": last_name,
                "phone": phone,
                "email": email,
                "answers": json.dumps(jsonable_encoder(answers)) if answers is not OMIT else OMIT,
            },
            files={
                **({"cv": cv} if cv is not None else {}),
                **({"photo": photo} if photo is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsApplication,
                    parse_obj_as(
                        type_=AtsApplication,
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

    def update_application(
        self,
        id: str,
        *,
        ats_application_phase_id: typing.Optional[int] = OMIT,
        qualified: typing.Optional[bool] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        personal_url: typing.Optional[str] = OMIT,
        disqualified_reason: typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason] = OMIT,
        cv: typing.Optional[bytes] = OMIT,
        photo: typing.Optional[bytes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AtsApplication]:
        """
        Update ATS Application data

        Parameters
        ----------
        id : str
            (Required)

        ats_application_phase_id : typing.Optional[int]

        qualified : typing.Optional[bool]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        personal_url : typing.Optional[str]

        disqualified_reason : typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason]

        cv : typing.Optional[bytes]

        photo : typing.Optional[bytes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsApplication]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/ats/applications/{encode_path_param(id)}",
            method="PUT",
            json={
                "ats_application_phase_id": ats_application_phase_id,
                "qualified": qualified,
                "first_name": first_name,
                "last_name": last_name,
                "phone": phone,
                "email": email,
                "personal_url": personal_url,
                "disqualified_reason": disqualified_reason,
                "cv": cv,
                "photo": photo,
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
                    AtsApplication,
                    parse_obj_as(
                        type_=AtsApplication,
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


class AsyncRawAtsApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def creates_an_application(
        self,
        *,
        ats_job_posting_id: int,
        source: PostV1AtsApplicationsRequestSource,
        medium: typing.Optional[str] = OMIT,
        ats_candidate_id: typing.Optional[int] = OMIT,
        cover_letter: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        cv: typing.Optional[core.File] = OMIT,
        photo: typing.Optional[core.File] = OMIT,
        answers: typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AtsApplication]:
        """
        This endpoint allows a consumer to create and store Ats Applications in Factorial

        Parameters
        ----------
        ats_job_posting_id : int

        source : PostV1AtsApplicationsRequestSource

        medium : typing.Optional[str]

        ats_candidate_id : typing.Optional[int]

        cover_letter : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        cv : typing.Optional[core.File]
            See core.File for more documentation

        photo : typing.Optional[core.File]
            See core.File for more documentation

        answers : typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsApplication]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/ats/applications",
            method="POST",
            data={
                "ats_job_posting_id": ats_job_posting_id,
                "source": source,
                "medium": medium,
                "ats_candidate_id": ats_candidate_id,
                "cover_letter": cover_letter,
                "first_name": first_name,
                "last_name": last_name,
                "phone": phone,
                "email": email,
                "answers": json.dumps(jsonable_encoder(answers)) if answers is not OMIT else OMIT,
            },
            files={
                **({"cv": cv} if cv is not None else {}),
                **({"photo": photo} if photo is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AtsApplication,
                    parse_obj_as(
                        type_=AtsApplication,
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

    async def update_application(
        self,
        id: str,
        *,
        ats_application_phase_id: typing.Optional[int] = OMIT,
        qualified: typing.Optional[bool] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        personal_url: typing.Optional[str] = OMIT,
        disqualified_reason: typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason] = OMIT,
        cv: typing.Optional[bytes] = OMIT,
        photo: typing.Optional[bytes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AtsApplication]:
        """
        Update ATS Application data

        Parameters
        ----------
        id : str
            (Required)

        ats_application_phase_id : typing.Optional[int]

        qualified : typing.Optional[bool]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        personal_url : typing.Optional[str]

        disqualified_reason : typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason]

        cv : typing.Optional[bytes]

        photo : typing.Optional[bytes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsApplication]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/ats/applications/{encode_path_param(id)}",
            method="PUT",
            json={
                "ats_application_phase_id": ats_application_phase_id,
                "qualified": qualified,
                "first_name": first_name,
                "last_name": last_name,
                "phone": phone,
                "email": email,
                "personal_url": personal_url,
                "disqualified_reason": disqualified_reason,
                "cv": cv,
                "photo": photo,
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
                    AtsApplication,
                    parse_obj_as(
                        type_=AtsApplication,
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
