

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.access_type_enum import AccessTypeEnum
from ..types.flow_create import FlowCreate
from ..types.flow_read import FlowRead
from ..types.graph_dump_response_output import GraphDumpResponseOutput
from ..types.http_validation_error import HttpValidationError
from .types.read_flows_api_v1flows_get_response import ReadFlowsApiV1FlowsGetResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFlowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_flows(
        self,
        *,
        remove_example_flows: typing.Optional[bool] = None,
        components_only: typing.Optional[bool] = None,
        get_all: typing.Optional[bool] = None,
        folder_id: typing.Optional[str] = None,
        header_flows: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReadFlowsApiV1FlowsGetResponse]:
        """
        Retrieve a list of flows with pagination support.

        Args:
            current_user (User): The current authenticated user.
            session (Session): The database session.
            settings_service (SettingsService): The settings service.
            components_only (bool, optional): Whether to return only components. Defaults to False.

            get_all (bool, optional): Whether to return all flows without pagination. Defaults to True.
            **This field must be True because of backward compatibility with the frontend - Release: 1.0.20**

            folder_id (UUID, optional): The project ID. Defaults to None.
            params (Params): Pagination parameters.
            remove_example_flows (bool, optional): Whether to remove example flows. Defaults to False.
            header_flows (bool, optional): Whether to return only specific headers of the flows. Defaults to False.

        Returns:
            list[FlowRead] | Page[FlowRead] | list[FlowHeader]
            A list of flows or a paginated response containing the list of flows or a list of flow headers.

        Parameters
        ----------
        remove_example_flows : typing.Optional[bool]

        components_only : typing.Optional[bool]

        get_all : typing.Optional[bool]

        folder_id : typing.Optional[str]

        header_flows : typing.Optional[bool]

        page : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReadFlowsApiV1FlowsGetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/",
            method="GET",
            params={
                "remove_example_flows": remove_example_flows,
                "components_only": components_only,
                "get_all": get_all,
                "folder_id": folder_id,
                "header_flows": header_flows,
                "page": page,
                "size": size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadFlowsApiV1FlowsGetResponse,
                    parse_obj_as(
                        type_=ReadFlowsApiV1FlowsGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_flow(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        icon_bg_color: typing.Optional[str] = OMIT,
        gradient: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        webhook: typing.Optional[bool] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FlowRead]:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        icon : typing.Optional[str]

        icon_bg_color : typing.Optional[str]

        gradient : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        is_component : typing.Optional[bool]

        updated_at : typing.Optional[dt.datetime]

        webhook : typing.Optional[bool]
            Can be used on the webhook endpoint

        endpoint_name : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        locked : typing.Optional[bool]

        mcp_enabled : typing.Optional[bool]
            Can be exposed in the MCP server

        action_name : typing.Optional[str]
            The name of the action associated with the flow

        action_description : typing.Optional[str]
            The description of the action associated with the flow

        access_type : typing.Optional[AccessTypeEnum]

        user_id : typing.Optional[str]

        folder_id : typing.Optional[str]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FlowRead]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/",
            method="POST",
            json={
                "name": name,
                "description": description,
                "icon": icon,
                "icon_bg_color": icon_bg_color,
                "gradient": gradient,
                "data": data,
                "is_component": is_component,
                "updated_at": updated_at,
                "webhook": webhook,
                "endpoint_name": endpoint_name,
                "tags": tags,
                "locked": locked,
                "mcp_enabled": mcp_enabled,
                "action_name": action_name,
                "action_description": action_description,
                "access_type": access_type,
                "user_id": user_id,
                "folder_id": folder_id,
                "fs_path": fs_path,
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
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_multiple_flows(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Delete multiple flows by their IDs.

        Args:
            flow_ids (List[str]): The list of flow IDs to delete.
            user (User, optional): The user making the request. Defaults to the current active user.
            db (Session, optional): The database session.

        Returns:
            dict: A dictionary containing the number of flows deleted.

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/",
            method="DELETE",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def read_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FlowRead]:
        """
        Read a flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FlowRead]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/flows/{encode_path_param(flow_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Delete a flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/flows/{encode_path_param(flow_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_flow(
        self,
        flow_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FlowRead]:
        """
        Update a flow.

        Parameters
        ----------
        flow_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        folder_id : typing.Optional[str]

        endpoint_name : typing.Optional[str]

        mcp_enabled : typing.Optional[bool]

        locked : typing.Optional[bool]

        action_name : typing.Optional[str]

        action_description : typing.Optional[str]

        access_type : typing.Optional[AccessTypeEnum]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FlowRead]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/flows/{encode_path_param(flow_id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "data": data,
                "folder_id": folder_id,
                "endpoint_name": endpoint_name,
                "mcp_enabled": mcp_enabled,
                "locked": locked,
                "action_name": action_name,
                "action_description": action_description,
                "access_type": access_type,
                "fs_path": fs_path,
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
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def read_public_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FlowRead]:
        """
        Read a public flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FlowRead]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/flows/public_flow/{encode_path_param(flow_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_flows(
        self, *, flows: typing.Sequence[FlowCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FlowRead]]:
        """
        Create multiple new flows.

        Parameters
        ----------
        flows : typing.Sequence[FlowCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FlowRead]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/batch/",
            method="POST",
            json={
                "flows": convert_and_respect_annotation_metadata(
                    object_=flows, annotation=typing.Sequence[FlowCreate], direction="write"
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
                    typing.List[FlowRead],
                    parse_obj_as(
                        type_=typing.List[FlowRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def upload_file(
        self,
        *,
        file: core.File,
        folder_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[FlowRead]]:
        """
        Upload flows from a file.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        folder_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FlowRead]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/upload/",
            method="POST",
            params={
                "folder_id": folder_id,
            },
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FlowRead],
                    parse_obj_as(
                        type_=typing.List[FlowRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def download_multiple_file(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Download all flows as a zip file.

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/download/",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def read_basic_examples(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FlowRead]]:
        """
        Retrieve a list of basic example flows.

        Args:
            session (Session): The database session.

        Returns:
            list[FlowRead]: A list of basic example flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FlowRead]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/flows/basic_examples/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FlowRead],
                    parse_obj_as(
                        type_=typing.List[FlowRead],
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

    def get_starter_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GraphDumpResponseOutput]]:
        """
        Get a list of starter projects.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GraphDumpResponseOutput]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/starter-projects/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GraphDumpResponseOutput],
                    parse_obj_as(
                        type_=typing.List[GraphDumpResponseOutput],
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


class AsyncRawFlowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_flows(
        self,
        *,
        remove_example_flows: typing.Optional[bool] = None,
        components_only: typing.Optional[bool] = None,
        get_all: typing.Optional[bool] = None,
        folder_id: typing.Optional[str] = None,
        header_flows: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReadFlowsApiV1FlowsGetResponse]:
        """
        Retrieve a list of flows with pagination support.

        Args:
            current_user (User): The current authenticated user.
            session (Session): The database session.
            settings_service (SettingsService): The settings service.
            components_only (bool, optional): Whether to return only components. Defaults to False.

            get_all (bool, optional): Whether to return all flows without pagination. Defaults to True.
            **This field must be True because of backward compatibility with the frontend - Release: 1.0.20**

            folder_id (UUID, optional): The project ID. Defaults to None.
            params (Params): Pagination parameters.
            remove_example_flows (bool, optional): Whether to remove example flows. Defaults to False.
            header_flows (bool, optional): Whether to return only specific headers of the flows. Defaults to False.

        Returns:
            list[FlowRead] | Page[FlowRead] | list[FlowHeader]
            A list of flows or a paginated response containing the list of flows or a list of flow headers.

        Parameters
        ----------
        remove_example_flows : typing.Optional[bool]

        components_only : typing.Optional[bool]

        get_all : typing.Optional[bool]

        folder_id : typing.Optional[str]

        header_flows : typing.Optional[bool]

        page : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReadFlowsApiV1FlowsGetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/",
            method="GET",
            params={
                "remove_example_flows": remove_example_flows,
                "components_only": components_only,
                "get_all": get_all,
                "folder_id": folder_id,
                "header_flows": header_flows,
                "page": page,
                "size": size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadFlowsApiV1FlowsGetResponse,
                    parse_obj_as(
                        type_=ReadFlowsApiV1FlowsGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_flow(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        icon_bg_color: typing.Optional[str] = OMIT,
        gradient: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        webhook: typing.Optional[bool] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FlowRead]:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        icon : typing.Optional[str]

        icon_bg_color : typing.Optional[str]

        gradient : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        is_component : typing.Optional[bool]

        updated_at : typing.Optional[dt.datetime]

        webhook : typing.Optional[bool]
            Can be used on the webhook endpoint

        endpoint_name : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        locked : typing.Optional[bool]

        mcp_enabled : typing.Optional[bool]
            Can be exposed in the MCP server

        action_name : typing.Optional[str]
            The name of the action associated with the flow

        action_description : typing.Optional[str]
            The description of the action associated with the flow

        access_type : typing.Optional[AccessTypeEnum]

        user_id : typing.Optional[str]

        folder_id : typing.Optional[str]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FlowRead]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/",
            method="POST",
            json={
                "name": name,
                "description": description,
                "icon": icon,
                "icon_bg_color": icon_bg_color,
                "gradient": gradient,
                "data": data,
                "is_component": is_component,
                "updated_at": updated_at,
                "webhook": webhook,
                "endpoint_name": endpoint_name,
                "tags": tags,
                "locked": locked,
                "mcp_enabled": mcp_enabled,
                "action_name": action_name,
                "action_description": action_description,
                "access_type": access_type,
                "user_id": user_id,
                "folder_id": folder_id,
                "fs_path": fs_path,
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
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_multiple_flows(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Delete multiple flows by their IDs.

        Args:
            flow_ids (List[str]): The list of flow IDs to delete.
            user (User, optional): The user making the request. Defaults to the current active user.
            db (Session, optional): The database session.

        Returns:
            dict: A dictionary containing the number of flows deleted.

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/",
            method="DELETE",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def read_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FlowRead]:
        """
        Read a flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FlowRead]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/flows/{encode_path_param(flow_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Delete a flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/flows/{encode_path_param(flow_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_flow(
        self,
        flow_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FlowRead]:
        """
        Update a flow.

        Parameters
        ----------
        flow_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        folder_id : typing.Optional[str]

        endpoint_name : typing.Optional[str]

        mcp_enabled : typing.Optional[bool]

        locked : typing.Optional[bool]

        action_name : typing.Optional[str]

        action_description : typing.Optional[str]

        access_type : typing.Optional[AccessTypeEnum]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FlowRead]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/flows/{encode_path_param(flow_id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "data": data,
                "folder_id": folder_id,
                "endpoint_name": endpoint_name,
                "mcp_enabled": mcp_enabled,
                "locked": locked,
                "action_name": action_name,
                "action_description": action_description,
                "access_type": access_type,
                "fs_path": fs_path,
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
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def read_public_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FlowRead]:
        """
        Read a public flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FlowRead]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/flows/public_flow/{encode_path_param(flow_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FlowRead,
                    parse_obj_as(
                        type_=FlowRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_flows(
        self, *, flows: typing.Sequence[FlowCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FlowRead]]:
        """
        Create multiple new flows.

        Parameters
        ----------
        flows : typing.Sequence[FlowCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FlowRead]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/batch/",
            method="POST",
            json={
                "flows": convert_and_respect_annotation_metadata(
                    object_=flows, annotation=typing.Sequence[FlowCreate], direction="write"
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
                    typing.List[FlowRead],
                    parse_obj_as(
                        type_=typing.List[FlowRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def upload_file(
        self,
        *,
        file: core.File,
        folder_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[FlowRead]]:
        """
        Upload flows from a file.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        folder_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FlowRead]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/upload/",
            method="POST",
            params={
                "folder_id": folder_id,
            },
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FlowRead],
                    parse_obj_as(
                        type_=typing.List[FlowRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def download_multiple_file(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Download all flows as a zip file.

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/download/",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def read_basic_examples(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FlowRead]]:
        """
        Retrieve a list of basic example flows.

        Args:
            session (Session): The database session.

        Returns:
            list[FlowRead]: A list of basic example flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FlowRead]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/flows/basic_examples/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FlowRead],
                    parse_obj_as(
                        type_=typing.List[FlowRead],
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

    async def get_starter_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GraphDumpResponseOutput]]:
        """
        Get a list of starter projects.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GraphDumpResponseOutput]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/starter-projects/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GraphDumpResponseOutput],
                    parse_obj_as(
                        type_=typing.List[GraphDumpResponseOutput],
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
