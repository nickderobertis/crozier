

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from ..types.switch_port import SwitchPort
from ..types.switch_port_list import SwitchPortList
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSwitchPortClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_switch_port_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SwitchPortList]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SwitchPortList]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchPortList,
                    parse_obj_as(
                        type_=SwitchPortList,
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

    def get_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SwitchPort]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SwitchPort]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number)}/{encode_path_param(channel_number)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchPort,
                    parse_obj_as(
                        type_=SwitchPort,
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

    def post_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number_)}/{encode_path_param(channel_number_)}",
            method="POST",
            json={
                "cage-number": cage_number,
                "channel-number": channel_number,
                "description": description,
                "display-name": display_name,
                "speed": speed,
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

    def delete_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number)}/{encode_path_param(channel_number)}",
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

    def get_switch_port_cage_number_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LeafRefOptions]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeafRefOptions]
            Leaf selection response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number_)}/{encode_path_param(channel_number_)}/cage-number/values",
            method="POST",
            json={
                "cage-number": cage_number,
                "channel-number": channel_number,
                "description": description,
                "display-name": display_name,
                "speed": speed,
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
                    LeafRefOptions,
                    parse_obj_as(
                        type_=LeafRefOptions,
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

    def get_switch_port_speed_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LeafRefOptions]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeafRefOptions]
            Leaf selection response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number_)}/{encode_path_param(channel_number_)}/speed/values",
            method="POST",
            json={
                "cage-number": cage_number,
                "channel-number": channel_number,
                "description": description,
                "display-name": display_name,
                "speed": speed,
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
                    LeafRefOptions,
                    parse_obj_as(
                        type_=LeafRefOptions,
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


class AsyncRawSwitchPortClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_switch_port_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SwitchPortList]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SwitchPortList]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchPortList,
                    parse_obj_as(
                        type_=SwitchPortList,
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

    async def get_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SwitchPort]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SwitchPort]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number)}/{encode_path_param(channel_number)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchPort,
                    parse_obj_as(
                        type_=SwitchPort,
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

    async def post_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number_)}/{encode_path_param(channel_number_)}",
            method="POST",
            json={
                "cage-number": cage_number,
                "channel-number": channel_number,
                "description": description,
                "display-name": display_name,
                "speed": speed,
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

    async def delete_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number)}/{encode_path_param(channel_number)}",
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

    async def get_switch_port_cage_number_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LeafRefOptions]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeafRefOptions]
            Leaf selection response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number_)}/{encode_path_param(channel_number_)}/cage-number/values",
            method="POST",
            json={
                "cage-number": cage_number,
                "channel-number": channel_number,
                "description": description,
                "display-name": display_name,
                "speed": speed,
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
                    LeafRefOptions,
                    parse_obj_as(
                        type_=LeafRefOptions,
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

    async def get_switch_port_speed_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LeafRefOptions]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeafRefOptions]
            Leaf selection response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/port/{encode_path_param(cage_number_)}/{encode_path_param(channel_number_)}/speed/values",
            method="POST",
            json={
                "cage-number": cage_number,
                "channel-number": channel_number,
                "description": description,
                "display-name": display_name,
                "speed": speed,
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
                    LeafRefOptions,
                    parse_obj_as(
                        type_=LeafRefOptions,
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
