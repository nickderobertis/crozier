

import datetime as dt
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
from ..types.change_model_array import ChangeModelArray
from ..types.comment_model import CommentModel
from ..types.extended_request_model import ExtendedRequestModel
from ..types.request_model import RequestModel
from ..types.request_model_principal import RequestModelPrincipal
from ..types.request_model_request_status import RequestModelRequestStatus
from ..types.user_model import UserModel
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRequestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def submit_a_new_request(
        self,
        *,
        changes: ChangeModelArray,
        justification: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExtendedRequestModel]:
        """
        Parameters
        ----------
        changes : ChangeModelArray

        justification : typing.Optional[str]

        dry_run : typing.Optional[bool]

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedRequestModel]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "request",
            method="POST",
            json={
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=ChangeModelArray, direction="write"
                ),
                "justification": justification,
                "dry_run": dry_run,
                "admin_auto_approve": admin_auto_approve,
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
                    ExtendedRequestModel,
                    parse_obj_as(
                        type_=ExtendedRequestModel,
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

    def get_a_list_of_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[RequestModel]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RequestModel]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "requests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RequestModel],
                    parse_obj_as(
                        type_=typing.List[RequestModel],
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

    def get_details_about_a_request(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExtendedRequestModel]:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedRequestModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"requests/{encode_path_param(request_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExtendedRequestModel,
                    parse_obj_as(
                        type_=ExtendedRequestModel,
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

    def update_a_request(
        self,
        request_id: str,
        *,
        changes: ChangeModelArray,
        principal: RequestModelPrincipal,
        timestamp: dt.datetime,
        requester_email: str,
        request_status: RequestModelRequestStatus,
        requester_info: typing.Optional[UserModel] = OMIT,
        reviewer: typing.Optional[str] = OMIT,
        comments: typing.Optional[typing.Sequence[CommentModel]] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        justification: typing.Optional[str] = OMIT,
        approvers: typing.Optional[typing.Sequence[str]] = OMIT,
        cross_account: typing.Optional[bool] = OMIT,
        arn_url: typing.Optional[str] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExtendedRequestModel]:
        """
        Parameters
        ----------
        request_id : str

        changes : ChangeModelArray

        principal : RequestModelPrincipal

        timestamp : dt.datetime

        requester_email : str

        request_status : RequestModelRequestStatus

        requester_info : typing.Optional[UserModel]

        reviewer : typing.Optional[str]

        comments : typing.Optional[typing.Sequence[CommentModel]]

        id : typing.Optional[str]

        request_url : typing.Optional[str]

        justification : typing.Optional[str]

        approvers : typing.Optional[typing.Sequence[str]]
            list of approvers, derived from approvers of `resource`s in `changes`

        cross_account : typing.Optional[bool]
            if true, the request touches cross-account resources

        arn_url : typing.Optional[str]
            the principal arn's URL

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedRequestModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"requests/{encode_path_param(request_id)}",
            method="PUT",
            json={
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=ChangeModelArray, direction="write"
                ),
                "requester_info": convert_and_respect_annotation_metadata(
                    object_=requester_info, annotation=UserModel, direction="write"
                ),
                "reviewer": reviewer,
                "comments": convert_and_respect_annotation_metadata(
                    object_=comments, annotation=typing.Sequence[CommentModel], direction="write"
                ),
                "id": id,
                "request_url": request_url,
                "principal": convert_and_respect_annotation_metadata(
                    object_=principal, annotation=RequestModelPrincipal, direction="write"
                ),
                "timestamp": timestamp,
                "justification": justification,
                "requester_email": requester_email,
                "approvers": approvers,
                "request_status": request_status,
                "cross_account": cross_account,
                "arn_url": arn_url,
                "admin_auto_approve": admin_auto_approve,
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
                    ExtendedRequestModel,
                    parse_obj_as(
                        type_=ExtendedRequestModel,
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


class AsyncRawRequestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def submit_a_new_request(
        self,
        *,
        changes: ChangeModelArray,
        justification: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExtendedRequestModel]:
        """
        Parameters
        ----------
        changes : ChangeModelArray

        justification : typing.Optional[str]

        dry_run : typing.Optional[bool]

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedRequestModel]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "request",
            method="POST",
            json={
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=ChangeModelArray, direction="write"
                ),
                "justification": justification,
                "dry_run": dry_run,
                "admin_auto_approve": admin_auto_approve,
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
                    ExtendedRequestModel,
                    parse_obj_as(
                        type_=ExtendedRequestModel,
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

    async def get_a_list_of_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[RequestModel]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RequestModel]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "requests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RequestModel],
                    parse_obj_as(
                        type_=typing.List[RequestModel],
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

    async def get_details_about_a_request(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExtendedRequestModel]:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedRequestModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"requests/{encode_path_param(request_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExtendedRequestModel,
                    parse_obj_as(
                        type_=ExtendedRequestModel,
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

    async def update_a_request(
        self,
        request_id: str,
        *,
        changes: ChangeModelArray,
        principal: RequestModelPrincipal,
        timestamp: dt.datetime,
        requester_email: str,
        request_status: RequestModelRequestStatus,
        requester_info: typing.Optional[UserModel] = OMIT,
        reviewer: typing.Optional[str] = OMIT,
        comments: typing.Optional[typing.Sequence[CommentModel]] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        justification: typing.Optional[str] = OMIT,
        approvers: typing.Optional[typing.Sequence[str]] = OMIT,
        cross_account: typing.Optional[bool] = OMIT,
        arn_url: typing.Optional[str] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExtendedRequestModel]:
        """
        Parameters
        ----------
        request_id : str

        changes : ChangeModelArray

        principal : RequestModelPrincipal

        timestamp : dt.datetime

        requester_email : str

        request_status : RequestModelRequestStatus

        requester_info : typing.Optional[UserModel]

        reviewer : typing.Optional[str]

        comments : typing.Optional[typing.Sequence[CommentModel]]

        id : typing.Optional[str]

        request_url : typing.Optional[str]

        justification : typing.Optional[str]

        approvers : typing.Optional[typing.Sequence[str]]
            list of approvers, derived from approvers of `resource`s in `changes`

        cross_account : typing.Optional[bool]
            if true, the request touches cross-account resources

        arn_url : typing.Optional[str]
            the principal arn's URL

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedRequestModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"requests/{encode_path_param(request_id)}",
            method="PUT",
            json={
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=ChangeModelArray, direction="write"
                ),
                "requester_info": convert_and_respect_annotation_metadata(
                    object_=requester_info, annotation=UserModel, direction="write"
                ),
                "reviewer": reviewer,
                "comments": convert_and_respect_annotation_metadata(
                    object_=comments, annotation=typing.Sequence[CommentModel], direction="write"
                ),
                "id": id,
                "request_url": request_url,
                "principal": convert_and_respect_annotation_metadata(
                    object_=principal, annotation=RequestModelPrincipal, direction="write"
                ),
                "timestamp": timestamp,
                "justification": justification,
                "requester_email": requester_email,
                "approvers": approvers,
                "request_status": request_status,
                "cross_account": cross_account,
                "arn_url": arn_url,
                "admin_auto_approve": admin_auto_approve,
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
                    ExtendedRequestModel,
                    parse_obj_as(
                        type_=ExtendedRequestModel,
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
