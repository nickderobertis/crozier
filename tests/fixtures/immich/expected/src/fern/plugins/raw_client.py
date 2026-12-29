

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.plugin_method_response_dto import PluginMethodResponseDto
from ..types.plugin_response_dto import PluginResponseDto
from ..types.plugin_template_response_dto import PluginTemplateResponseDto
from ..types.workflow_trigger import WorkflowTrigger
from ..types.workflow_type import WorkflowType
from pydantic import ValidationError


class RawPluginsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_plugins(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[PluginResponseDto]]:
        """
        Retrieve a list of plugins available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin is enabled

        id : typing.Optional[str]
            Plugin ID

        name : typing.Optional[str]

        title : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PluginResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "plugins",
            method="GET",
            params={
                "description": description,
                "enabled": enabled,
                "id": id,
                "name": name,
                "title": title,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PluginResponseDto],
                    parse_obj_as(
                        type_=typing.List[PluginResponseDto],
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

    def search_plugin_methods(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        plugin_name: typing.Optional[str] = None,
        plugin_version: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        type: typing.Optional[WorkflowType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[PluginMethodResponseDto]]:
        """
        Retrieve a list of plugin methods

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin method is enabled

        id : typing.Optional[str]
            Plugin method ID

        name : typing.Optional[str]

        plugin_name : typing.Optional[str]
            Plugin name

        plugin_version : typing.Optional[str]
            Plugin version

        title : typing.Optional[str]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger

        type : typing.Optional[WorkflowType]
            Workflow types

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PluginMethodResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "plugins/methods",
            method="GET",
            params={
                "description": description,
                "enabled": enabled,
                "id": id,
                "name": name,
                "pluginName": plugin_name,
                "pluginVersion": plugin_version,
                "title": title,
                "trigger": trigger,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PluginMethodResponseDto],
                    parse_obj_as(
                        type_=typing.List[PluginMethodResponseDto],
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

    def search_plugin_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PluginTemplateResponseDto]]:
        """
        Retrieve workflow templates provided by installed plugins

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PluginTemplateResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "plugins/templates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PluginTemplateResponseDto],
                    parse_obj_as(
                        type_=typing.List[PluginTemplateResponseDto],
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

    def get_plugin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PluginResponseDto]:
        """
        Retrieve information about a specific plugin by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PluginResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"plugins/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PluginResponseDto,
                    parse_obj_as(
                        type_=PluginResponseDto,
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


class AsyncRawPluginsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_plugins(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[PluginResponseDto]]:
        """
        Retrieve a list of plugins available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin is enabled

        id : typing.Optional[str]
            Plugin ID

        name : typing.Optional[str]

        title : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PluginResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "plugins",
            method="GET",
            params={
                "description": description,
                "enabled": enabled,
                "id": id,
                "name": name,
                "title": title,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PluginResponseDto],
                    parse_obj_as(
                        type_=typing.List[PluginResponseDto],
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

    async def search_plugin_methods(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        plugin_name: typing.Optional[str] = None,
        plugin_version: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        type: typing.Optional[WorkflowType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[PluginMethodResponseDto]]:
        """
        Retrieve a list of plugin methods

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin method is enabled

        id : typing.Optional[str]
            Plugin method ID

        name : typing.Optional[str]

        plugin_name : typing.Optional[str]
            Plugin name

        plugin_version : typing.Optional[str]
            Plugin version

        title : typing.Optional[str]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger

        type : typing.Optional[WorkflowType]
            Workflow types

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PluginMethodResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "plugins/methods",
            method="GET",
            params={
                "description": description,
                "enabled": enabled,
                "id": id,
                "name": name,
                "pluginName": plugin_name,
                "pluginVersion": plugin_version,
                "title": title,
                "trigger": trigger,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PluginMethodResponseDto],
                    parse_obj_as(
                        type_=typing.List[PluginMethodResponseDto],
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

    async def search_plugin_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PluginTemplateResponseDto]]:
        """
        Retrieve workflow templates provided by installed plugins

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PluginTemplateResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "plugins/templates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PluginTemplateResponseDto],
                    parse_obj_as(
                        type_=typing.List[PluginTemplateResponseDto],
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

    async def get_plugin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PluginResponseDto]:
        """
        Retrieve information about a specific plugin by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PluginResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"plugins/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PluginResponseDto,
                    parse_obj_as(
                        type_=PluginResponseDto,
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
