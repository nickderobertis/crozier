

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.project import Project
from ..types.project_platform import ProjectPlatform
from ..types.project_sdks_item import ProjectSdksItem
from ..types.project_status import ProjectStatus
from ..types.project_third_party_platform import ProjectThirdPartyPlatform
from ..types.web_snippet import WebSnippet
from ..types.web_snippet_update import WebSnippetUpdate
from .types.project_update_status import ProjectUpdateStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_projects(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Project]]:
        """
        Get a list of all the Projects in your account, with associated metadata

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
        HttpResponse[typing.List[Project]]
            Return all Projects
        """
        _response = self._client_wrapper.httpx_client.request(
            "projects",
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
                    typing.List[Project],
                    parse_obj_as(
                        type_=typing.List[Project],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_project(
        self,
        *,
        name: str,
        account_id: typing.Optional[int] = OMIT,
        confidence_threshold: typing.Optional[float] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        dcp_service_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_flags_enabled: typing.Optional[bool] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        platform: typing.Optional[ProjectPlatform] = OMIT,
        sdks: typing.Optional[typing.Sequence[ProjectSdksItem]] = OMIT,
        socket_token: typing.Optional[str] = OMIT,
        status: typing.Optional[ProjectStatus] = OMIT,
        third_party_platform: typing.Optional[ProjectThirdPartyPlatform] = OMIT,
        web_snippet: typing.Optional[WebSnippet] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Project]:
        """
        Create a new Project in your account

        Parameters
        ----------
        name : str
            The name of the Project

        account_id : typing.Optional[int]
            The account the Project is associated with

        confidence_threshold : typing.Optional[float]
            The significance level at which you would like to declare winning and losing variations. A lower number minimizes the time needed to declare a winning or losing variation, but increases the risk that your results aren't true winners and losers. The precision for this number is up to 4 decimal places

        created : typing.Optional[dt.datetime]
            The time that the Project was originally created

        dcp_service_id : typing.Optional[int]
            The ID of a Dynamic Customer Profile Service associated with this Project

        description : typing.Optional[str]
            A short description of the Project

        id : typing.Optional[int]
            The unique identifier for the Project

        is_classic : typing.Optional[bool]
            If `is_classic` is true it means that the project doesn't have Optimizely X enabled. In other words: this project is Optimizely Classic only. The v2 REST API can only be used for Optimizely X objects (with the exception of Audiences and Projects, which can be shared between Optimizely X and Classic), so when `is_classic` is set to true you will need to use the v1 API

        is_flags_enabled : typing.Optional[bool]
            If is_flags_enabled is true, this project uses the new Flags-First user experience and will use the [Flags API](https://library.optimizely.com/docs/api/flags/v1/index.html) to make changes to entities.

        last_modified : typing.Optional[dt.datetime]
            The time the Project was last modified

        platform : typing.Optional[ProjectPlatform]
            The platform of the Project

        sdks : typing.Optional[typing.Sequence[ProjectSdksItem]]
            For Full Stack, Mobile, and OTT projects, the language used for the SDK

        socket_token : typing.Optional[str]
            The token used to identify your mobile app to Optimizely (mobile only)

        status : typing.Optional[ProjectStatus]
            The current status of the Project

        third_party_platform : typing.Optional[ProjectThirdPartyPlatform]
            The third party platform with which the project is intended to be used. When this is set, a project might have special restrictions. This can have a value of "salesforce" but defaults to null. In order to set this field, an account must have the third party platforms feature and be a fullstack project.

        web_snippet : typing.Optional[WebSnippet]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Project]
            Return the created Project
        """
        _response = self._client_wrapper.httpx_client.request(
            "projects",
            method="POST",
            json={
                "account_id": account_id,
                "confidence_threshold": confidence_threshold,
                "created": created,
                "dcp_service_id": dcp_service_id,
                "description": description,
                "id": id,
                "is_classic": is_classic,
                "is_flags_enabled": is_flags_enabled,
                "last_modified": last_modified,
                "name": name,
                "platform": platform,
                "sdks": sdks,
                "socket_token": socket_token,
                "status": status,
                "third_party_platform": third_party_platform,
                "web_snippet": convert_and_respect_annotation_metadata(
                    object_=web_snippet, annotation=WebSnippet, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Project,
                    parse_obj_as(
                        type_=Project,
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

    def get_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Project]:
        """
        Get all the properties of a single Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Project]
            Return Project info
        """
        _response = self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Project,
                    parse_obj_as(
                        type_=Project,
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

    def update_project(
        self,
        project_id: int,
        *,
        confidence_threshold: typing.Optional[float] = OMIT,
        dcp_service_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        status: typing.Optional[ProjectUpdateStatus] = OMIT,
        web_snippet: typing.Optional[WebSnippetUpdate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Project]:
        """
        Update a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you want to change

        confidence_threshold : typing.Optional[float]
            The significance level at which you would like to declare winning and losing variations. A lower number minimizes the time needed to declare a winning or losing variation, but increases the risk that your results aren't true winners and losers. The precision for this number is up to 4 decimal places.

        dcp_service_id : typing.Optional[int]
            The ID of a Dynamic Customer Profile Service associated with this Project

        description : typing.Optional[str]
            A short description of the Project

        name : typing.Optional[str]
            The name of the Project

        status : typing.Optional[ProjectUpdateStatus]
            The current status of the Project

        web_snippet : typing.Optional[WebSnippetUpdate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Project]
            Return the updated Project
        """
        _response = self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}",
            method="PATCH",
            json={
                "confidence_threshold": confidence_threshold,
                "dcp_service_id": dcp_service_id,
                "description": description,
                "name": name,
                "status": status,
                "web_snippet": convert_and_respect_annotation_metadata(
                    object_=web_snippet, annotation=WebSnippetUpdate, direction="write"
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
                    Project,
                    parse_obj_as(
                        type_=Project,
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


class AsyncRawProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_projects(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Project]]:
        """
        Get a list of all the Projects in your account, with associated metadata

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
        AsyncHttpResponse[typing.List[Project]]
            Return all Projects
        """
        _response = await self._client_wrapper.httpx_client.request(
            "projects",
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
                    typing.List[Project],
                    parse_obj_as(
                        type_=typing.List[Project],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_project(
        self,
        *,
        name: str,
        account_id: typing.Optional[int] = OMIT,
        confidence_threshold: typing.Optional[float] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        dcp_service_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_flags_enabled: typing.Optional[bool] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        platform: typing.Optional[ProjectPlatform] = OMIT,
        sdks: typing.Optional[typing.Sequence[ProjectSdksItem]] = OMIT,
        socket_token: typing.Optional[str] = OMIT,
        status: typing.Optional[ProjectStatus] = OMIT,
        third_party_platform: typing.Optional[ProjectThirdPartyPlatform] = OMIT,
        web_snippet: typing.Optional[WebSnippet] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Project]:
        """
        Create a new Project in your account

        Parameters
        ----------
        name : str
            The name of the Project

        account_id : typing.Optional[int]
            The account the Project is associated with

        confidence_threshold : typing.Optional[float]
            The significance level at which you would like to declare winning and losing variations. A lower number minimizes the time needed to declare a winning or losing variation, but increases the risk that your results aren't true winners and losers. The precision for this number is up to 4 decimal places

        created : typing.Optional[dt.datetime]
            The time that the Project was originally created

        dcp_service_id : typing.Optional[int]
            The ID of a Dynamic Customer Profile Service associated with this Project

        description : typing.Optional[str]
            A short description of the Project

        id : typing.Optional[int]
            The unique identifier for the Project

        is_classic : typing.Optional[bool]
            If `is_classic` is true it means that the project doesn't have Optimizely X enabled. In other words: this project is Optimizely Classic only. The v2 REST API can only be used for Optimizely X objects (with the exception of Audiences and Projects, which can be shared between Optimizely X and Classic), so when `is_classic` is set to true you will need to use the v1 API

        is_flags_enabled : typing.Optional[bool]
            If is_flags_enabled is true, this project uses the new Flags-First user experience and will use the [Flags API](https://library.optimizely.com/docs/api/flags/v1/index.html) to make changes to entities.

        last_modified : typing.Optional[dt.datetime]
            The time the Project was last modified

        platform : typing.Optional[ProjectPlatform]
            The platform of the Project

        sdks : typing.Optional[typing.Sequence[ProjectSdksItem]]
            For Full Stack, Mobile, and OTT projects, the language used for the SDK

        socket_token : typing.Optional[str]
            The token used to identify your mobile app to Optimizely (mobile only)

        status : typing.Optional[ProjectStatus]
            The current status of the Project

        third_party_platform : typing.Optional[ProjectThirdPartyPlatform]
            The third party platform with which the project is intended to be used. When this is set, a project might have special restrictions. This can have a value of "salesforce" but defaults to null. In order to set this field, an account must have the third party platforms feature and be a fullstack project.

        web_snippet : typing.Optional[WebSnippet]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Project]
            Return the created Project
        """
        _response = await self._client_wrapper.httpx_client.request(
            "projects",
            method="POST",
            json={
                "account_id": account_id,
                "confidence_threshold": confidence_threshold,
                "created": created,
                "dcp_service_id": dcp_service_id,
                "description": description,
                "id": id,
                "is_classic": is_classic,
                "is_flags_enabled": is_flags_enabled,
                "last_modified": last_modified,
                "name": name,
                "platform": platform,
                "sdks": sdks,
                "socket_token": socket_token,
                "status": status,
                "third_party_platform": third_party_platform,
                "web_snippet": convert_and_respect_annotation_metadata(
                    object_=web_snippet, annotation=WebSnippet, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Project,
                    parse_obj_as(
                        type_=Project,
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

    async def get_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Project]:
        """
        Get all the properties of a single Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Project]
            Return Project info
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Project,
                    parse_obj_as(
                        type_=Project,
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

    async def update_project(
        self,
        project_id: int,
        *,
        confidence_threshold: typing.Optional[float] = OMIT,
        dcp_service_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        status: typing.Optional[ProjectUpdateStatus] = OMIT,
        web_snippet: typing.Optional[WebSnippetUpdate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Project]:
        """
        Update a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you want to change

        confidence_threshold : typing.Optional[float]
            The significance level at which you would like to declare winning and losing variations. A lower number minimizes the time needed to declare a winning or losing variation, but increases the risk that your results aren't true winners and losers. The precision for this number is up to 4 decimal places.

        dcp_service_id : typing.Optional[int]
            The ID of a Dynamic Customer Profile Service associated with this Project

        description : typing.Optional[str]
            A short description of the Project

        name : typing.Optional[str]
            The name of the Project

        status : typing.Optional[ProjectUpdateStatus]
            The current status of the Project

        web_snippet : typing.Optional[WebSnippetUpdate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Project]
            Return the updated Project
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}",
            method="PATCH",
            json={
                "confidence_threshold": confidence_threshold,
                "dcp_service_id": dcp_service_id,
                "description": description,
                "name": name,
                "status": status,
                "web_snippet": convert_and_respect_annotation_metadata(
                    object_=web_snippet, annotation=WebSnippetUpdate, direction="write"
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
                    Project,
                    parse_obj_as(
                        type_=Project,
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
