

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.trigger import Trigger
from ..types.trigger_kind import TriggerKind
from ..types.trigger_list import TriggerList
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listbydataboxedgedevice(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TriggerList]:
        """
        Lists all the triggers configured in the device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        api_version : str
            The API version.

        expand : typing.Optional[str]
            Specify $filter='CustomContextTag eq <tag>' to filter on custom context tag property

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TriggerList]
            List all the triggers configured in the device
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers",
            method="GET",
            params={
                "api-version": api_version,
                "$expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TriggerList,
                    parse_obj_as(
                        type_=TriggerList,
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

    def get(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Trigger]:
        """
        Get a specific trigger by name.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Trigger]
            The trigger.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers/{encode_path_param(name)}",
            method="GET",
            params={
                "api-version": api_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Trigger,
                    parse_obj_as(
                        type_=Trigger,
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

    def createorupdate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name_: str,
        *,
        api_version: str,
        kind: TriggerKind,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Trigger]:
        """
        Creates or updates a trigger.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            Creates or updates a trigger

        name_ : str
            The trigger name.

        api_version : str
            The API version.

        kind : TriggerKind
            Trigger Kind.

        id : typing.Optional[str]
            The path ID that uniquely identifies the object.

        name : typing.Optional[str]
            The object name.

        type : typing.Optional[str]
            The hierarchical type of the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Trigger]
            Successfully created or updated the trigger.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers/{encode_path_param(name_)}",
            method="PUT",
            params={
                "api-version": api_version,
            },
            json={
                "kind": kind,
                "id": id,
                "name": name,
                "type": type,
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
                    Trigger,
                    parse_obj_as(
                        type_=Trigger,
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

    def delete(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Deletes the trigger on the gateway device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers/{encode_path_param(name)}",
            method="DELETE",
            params={
                "api-version": api_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listbydataboxedgedevice(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TriggerList]:
        """
        Lists all the triggers configured in the device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        api_version : str
            The API version.

        expand : typing.Optional[str]
            Specify $filter='CustomContextTag eq <tag>' to filter on custom context tag property

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TriggerList]
            List all the triggers configured in the device
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers",
            method="GET",
            params={
                "api-version": api_version,
                "$expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TriggerList,
                    parse_obj_as(
                        type_=TriggerList,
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

    async def get(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Trigger]:
        """
        Get a specific trigger by name.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Trigger]
            The trigger.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers/{encode_path_param(name)}",
            method="GET",
            params={
                "api-version": api_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Trigger,
                    parse_obj_as(
                        type_=Trigger,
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

    async def createorupdate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name_: str,
        *,
        api_version: str,
        kind: TriggerKind,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Trigger]:
        """
        Creates or updates a trigger.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            Creates or updates a trigger

        name_ : str
            The trigger name.

        api_version : str
            The API version.

        kind : TriggerKind
            Trigger Kind.

        id : typing.Optional[str]
            The path ID that uniquely identifies the object.

        name : typing.Optional[str]
            The object name.

        type : typing.Optional[str]
            The hierarchical type of the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Trigger]
            Successfully created or updated the trigger.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers/{encode_path_param(name_)}",
            method="PUT",
            params={
                "api-version": api_version,
            },
            json={
                "kind": kind,
                "id": id,
                "name": name,
                "type": type,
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
                    Trigger,
                    parse_obj_as(
                        type_=Trigger,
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

    async def delete(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Deletes the trigger on the gateway device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}/resourceGroups/{encode_path_param(resource_group_name)}/providers/Microsoft.DataBoxEdge/dataBoxEdgeDevices/{encode_path_param(device_name)}/triggers/{encode_path_param(name)}",
            method="DELETE",
            params={
                "api-version": api_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
