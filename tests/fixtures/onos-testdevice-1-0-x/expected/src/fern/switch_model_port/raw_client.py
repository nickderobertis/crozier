

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.switch_model_port import SwitchModelPort
from ..types.switch_model_port_list import SwitchModelPortList
from ..types.switch_model_port_speeds import SwitchModelPortSpeeds
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSwitchModelPortClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_switch_model_port_list(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SwitchModelPortList]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SwitchModelPortList]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchModelPortList,
                    parse_obj_as(
                        type_=SwitchModelPortList,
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

    def get_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SwitchModelPort]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SwitchModelPort]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port/{encode_path_param(cage_number)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchModelPort,
                    parse_obj_as(
                        type_=SwitchModelPort,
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

    def post_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number_: str,
        *,
        cage_number: int,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        max_channel: typing.Optional[int] = OMIT,
        speeds: typing.Optional[SwitchModelPortSpeeds] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number_ : str
            key {cage-number}

        cage_number : int
            identifier of the cage - physical port on switch

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        max_channel : typing.Optional[int]
            A splitter can divide the port in to channels.
            The default value 0 indicates the port is not channelizable

        speeds : typing.Optional[SwitchModelPortSpeeds]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port/{encode_path_param(cage_number_)}",
            method="POST",
            json={
                "cage-number": cage_number,
                "description": description,
                "display-name": display_name,
                "max-channel": max_channel,
                "speeds": speeds,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def delete_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port/{encode_path_param(cage_number)}",
            method="DELETE",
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


class AsyncRawSwitchModelPortClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_switch_model_port_list(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SwitchModelPortList]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SwitchModelPortList]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchModelPortList,
                    parse_obj_as(
                        type_=SwitchModelPortList,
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

    async def get_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SwitchModelPort]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SwitchModelPort]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port/{encode_path_param(cage_number)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchModelPort,
                    parse_obj_as(
                        type_=SwitchModelPort,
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

    async def post_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number_: str,
        *,
        cage_number: int,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        max_channel: typing.Optional[int] = OMIT,
        speeds: typing.Optional[SwitchModelPortSpeeds] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number_ : str
            key {cage-number}

        cage_number : int
            identifier of the cage - physical port on switch

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        max_channel : typing.Optional[int]
            A splitter can divide the port in to channels.
            The default value 0 indicates the port is not channelizable

        speeds : typing.Optional[SwitchModelPortSpeeds]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port/{encode_path_param(cage_number_)}",
            method="POST",
            json={
                "cage-number": cage_number,
                "description": description,
                "display-name": display_name,
                "max-channel": max_channel,
                "speeds": speeds,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def delete_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch-model/{encode_path_param(switch_model_id)}/port/{encode_path_param(cage_number)}",
            method="DELETE",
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
