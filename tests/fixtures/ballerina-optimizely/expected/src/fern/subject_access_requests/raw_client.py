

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.subject_access_request import SubjectAccessRequest
from ..types.subject_access_request_data_type import SubjectAccessRequestDataType
from ..types.subject_access_request_identifier_type import SubjectAccessRequestIdentifierType
from ..types.subject_access_request_request_type import SubjectAccessRequestRequestType
from ..types.subject_access_request_status import SubjectAccessRequestStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubjectAccessRequestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_sar_requests_by_account(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[SubjectAccessRequest]]:
        """
        Fetch Subject Access Requests submitted from your account

        Parameters
        ----------
        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SubjectAccessRequest]]
            Return Subject Access Request info
        """
        _response = self._client_wrapper.httpx_client.request(
            "subject-access-requests",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SubjectAccessRequest],
                    parse_obj_as(
                        type_=typing.List[SubjectAccessRequest],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def create_sar_request(
        self,
        *,
        data_type: SubjectAccessRequestDataType,
        identifier: str,
        identifier_type: SubjectAccessRequestIdentifierType,
        request_type: SubjectAccessRequestRequestType,
        account_id: typing.Optional[int] = OMIT,
        completed_at_time: typing.Optional[dt.datetime] = OMIT,
        expired_at_time: typing.Optional[dt.datetime] = OMIT,
        export_location: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        processing_started_time: typing.Optional[dt.datetime] = OMIT,
        requested_at_time: typing.Optional[dt.datetime] = OMIT,
        sla_deadline_time: typing.Optional[dt.datetime] = OMIT,
        status: typing.Optional[SubjectAccessRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubjectAccessRequest]:
        """
        Create a Subject Access Request

        Parameters
        ----------
        data_type : SubjectAccessRequestDataType
            <p>The type of data to be accessed or deleted. The two options are:</p>

            <ul>
                <li><code>user</code> - End users (also known as <em>Collaborators</em>) that are added to the accounts of our customers. A user can be a <a href="https://help.optimizely.com/Set_Up_Optimizely/Manage_collaborators_in_Optimizely_X" rel="internal"><u>collaborator</u></a> on multiple accounts.</li>
                <li><code>visitor</code> - Visitors who visit or use our customers’ websites, apps and other digital products. Optimizely stores visitor data to calculate experiment results and to tailor content.</li>
            </ul>

        identifier : str
            The identifier value that you would like us to use when searching. If <code>user</code> was selected in the previous step, the identifier will be the email address for the User.

        identifier_type : SubjectAccessRequestIdentifierType
            <p>User data is identified by the email address used to create the end user account. The endpoint only accepts the <code>email</code> datatype if you selected <code>user</code> for <strong>Datatype</strong>.<br>
            <br>
            If you selected <code>visitor</code> for <strong>data_type</strong>, you can select 5 options for personal identifier types:</p>

            <ul>
                <li>
                <p><code>dcp_id</code> - Any ID used to identify targeting records in Optimizely.</p>
                </li>
                <li>
                <p><code>email</code> - The email address of a visitor.</p>
                </li>
                <li>
                <p><code>fullstack_id</code> - The unique identifier used for Full Stack experiments.</p>
                </li>
                <li>
                <p><code>optimizely_end_user_id</code> - An Optimizely generated user cookie.</p>
                </li>
                <li>
                <p><code>other</code> -&nbsp;Any other identifier that was uploaded to Optimizely.</p>
                </li>
            </ul>

        request_type : SubjectAccessRequestRequestType
            <code>delete</code> - Removes all data within an account that is associated to the identifier defined in the identifier field.
            <br>
            <code>access</code> - Finds all data stored in Optimizely systems associated to the identifier defined in the identifier field and exports it to an AWS S3 bucket for you to access.

        account_id : typing.Optional[int]
            The Account ID for the account the Subject Access Request will be executed.

        completed_at_time : typing.Optional[dt.datetime]
            The time when the request was completed.

        expired_at_time : typing.Optional[dt.datetime]
            Time when the url expires (7 days from the completed_at_time)

        export_location : typing.Optional[str]
            The location to which the data will be exported. The data will be made accessible in a AWS S3 bucket.

        id : typing.Optional[int]
            The Subject Access Request ID.

        processing_started_time : typing.Optional[dt.datetime]
            The time when the processing of the Subject Access Request started.

        requested_at_time : typing.Optional[dt.datetime]
            The time when the Subject Access Request was submitted.

        sla_deadline_time : typing.Optional[dt.datetime]
            The time by which the Subject Access Request must be completed.

        status : typing.Optional[SubjectAccessRequestStatus]
            The status of the Subject Access Request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubjectAccessRequest]
            Return the created SubjectAccessRequest
        """
        _response = self._client_wrapper.httpx_client.request(
            "subject-access-requests",
            method="POST",
            json={
                "account_id": account_id,
                "completed_at_time": completed_at_time,
                "data_type": data_type,
                "expired_at_time": expired_at_time,
                "export_location": export_location,
                "id": id,
                "identifier": identifier,
                "identifier_type": identifier_type,
                "processing_started_time": processing_started_time,
                "request_type": request_type,
                "requested_at_time": requested_at_time,
                "sla_deadline_time": sla_deadline_time,
                "status": status,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubjectAccessRequest,
                    parse_obj_as(
                        type_=SubjectAccessRequest,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def get_sar_request(
        self, request_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SubjectAccessRequest]:
        """
        Get Subject Access Requests by request id

        Parameters
        ----------
        request_id : int
            The ID of the Subject Access Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubjectAccessRequest]
            Return Subject Access Request info
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subject-access-requests/{encode_path_param(request_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubjectAccessRequest,
                    parse_obj_as(
                        type_=SubjectAccessRequest,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawSubjectAccessRequestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_sar_requests_by_account(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[SubjectAccessRequest]]:
        """
        Fetch Subject Access Requests submitted from your account

        Parameters
        ----------
        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SubjectAccessRequest]]
            Return Subject Access Request info
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subject-access-requests",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SubjectAccessRequest],
                    parse_obj_as(
                        type_=typing.List[SubjectAccessRequest],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def create_sar_request(
        self,
        *,
        data_type: SubjectAccessRequestDataType,
        identifier: str,
        identifier_type: SubjectAccessRequestIdentifierType,
        request_type: SubjectAccessRequestRequestType,
        account_id: typing.Optional[int] = OMIT,
        completed_at_time: typing.Optional[dt.datetime] = OMIT,
        expired_at_time: typing.Optional[dt.datetime] = OMIT,
        export_location: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        processing_started_time: typing.Optional[dt.datetime] = OMIT,
        requested_at_time: typing.Optional[dt.datetime] = OMIT,
        sla_deadline_time: typing.Optional[dt.datetime] = OMIT,
        status: typing.Optional[SubjectAccessRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubjectAccessRequest]:
        """
        Create a Subject Access Request

        Parameters
        ----------
        data_type : SubjectAccessRequestDataType
            <p>The type of data to be accessed or deleted. The two options are:</p>

            <ul>
                <li><code>user</code> - End users (also known as <em>Collaborators</em>) that are added to the accounts of our customers. A user can be a <a href="https://help.optimizely.com/Set_Up_Optimizely/Manage_collaborators_in_Optimizely_X" rel="internal"><u>collaborator</u></a> on multiple accounts.</li>
                <li><code>visitor</code> - Visitors who visit or use our customers’ websites, apps and other digital products. Optimizely stores visitor data to calculate experiment results and to tailor content.</li>
            </ul>

        identifier : str
            The identifier value that you would like us to use when searching. If <code>user</code> was selected in the previous step, the identifier will be the email address for the User.

        identifier_type : SubjectAccessRequestIdentifierType
            <p>User data is identified by the email address used to create the end user account. The endpoint only accepts the <code>email</code> datatype if you selected <code>user</code> for <strong>Datatype</strong>.<br>
            <br>
            If you selected <code>visitor</code> for <strong>data_type</strong>, you can select 5 options for personal identifier types:</p>

            <ul>
                <li>
                <p><code>dcp_id</code> - Any ID used to identify targeting records in Optimizely.</p>
                </li>
                <li>
                <p><code>email</code> - The email address of a visitor.</p>
                </li>
                <li>
                <p><code>fullstack_id</code> - The unique identifier used for Full Stack experiments.</p>
                </li>
                <li>
                <p><code>optimizely_end_user_id</code> - An Optimizely generated user cookie.</p>
                </li>
                <li>
                <p><code>other</code> -&nbsp;Any other identifier that was uploaded to Optimizely.</p>
                </li>
            </ul>

        request_type : SubjectAccessRequestRequestType
            <code>delete</code> - Removes all data within an account that is associated to the identifier defined in the identifier field.
            <br>
            <code>access</code> - Finds all data stored in Optimizely systems associated to the identifier defined in the identifier field and exports it to an AWS S3 bucket for you to access.

        account_id : typing.Optional[int]
            The Account ID for the account the Subject Access Request will be executed.

        completed_at_time : typing.Optional[dt.datetime]
            The time when the request was completed.

        expired_at_time : typing.Optional[dt.datetime]
            Time when the url expires (7 days from the completed_at_time)

        export_location : typing.Optional[str]
            The location to which the data will be exported. The data will be made accessible in a AWS S3 bucket.

        id : typing.Optional[int]
            The Subject Access Request ID.

        processing_started_time : typing.Optional[dt.datetime]
            The time when the processing of the Subject Access Request started.

        requested_at_time : typing.Optional[dt.datetime]
            The time when the Subject Access Request was submitted.

        sla_deadline_time : typing.Optional[dt.datetime]
            The time by which the Subject Access Request must be completed.

        status : typing.Optional[SubjectAccessRequestStatus]
            The status of the Subject Access Request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubjectAccessRequest]
            Return the created SubjectAccessRequest
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subject-access-requests",
            method="POST",
            json={
                "account_id": account_id,
                "completed_at_time": completed_at_time,
                "data_type": data_type,
                "expired_at_time": expired_at_time,
                "export_location": export_location,
                "id": id,
                "identifier": identifier,
                "identifier_type": identifier_type,
                "processing_started_time": processing_started_time,
                "request_type": request_type,
                "requested_at_time": requested_at_time,
                "sla_deadline_time": sla_deadline_time,
                "status": status,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubjectAccessRequest,
                    parse_obj_as(
                        type_=SubjectAccessRequest,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def get_sar_request(
        self, request_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SubjectAccessRequest]:
        """
        Get Subject Access Requests by request id

        Parameters
        ----------
        request_id : int
            The ID of the Subject Access Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubjectAccessRequest]
            Return Subject Access Request info
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subject-access-requests/{encode_path_param(request_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubjectAccessRequest,
                    parse_obj_as(
                        type_=SubjectAccessRequest,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
