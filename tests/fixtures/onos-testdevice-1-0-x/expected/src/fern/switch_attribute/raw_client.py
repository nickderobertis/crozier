

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.switch_attribute import SwitchAttribute
from ..types.switch_attribute_list import SwitchAttributeList
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSwitchAttributeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_switch_attribute_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SwitchAttributeList]:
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
        HttpResponse[SwitchAttributeList]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchAttributeList,
                    parse_obj_as(
                        type_=SwitchAttributeList,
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

    def get_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SwitchAttribute]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SwitchAttribute]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute/{encode_path_param(attribute_key)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchAttribute,
                    parse_obj_as(
                        type_=SwitchAttribute,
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

    def post_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key_: str,
        *,
        attribute_key: str,
        value: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key_ : str
            key {attribute-key}

        attribute_key : str
            the key in a map of attributes

        value : str
            the value of attribute-key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute/{encode_path_param(attribute_key_)}",
            method="POST",
            json={
                "attribute-key": attribute_key,
                "value": value,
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

    def delete_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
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

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute/{encode_path_param(attribute_key)}",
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


class AsyncRawSwitchAttributeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_switch_attribute_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SwitchAttributeList]:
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
        AsyncHttpResponse[SwitchAttributeList]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchAttributeList,
                    parse_obj_as(
                        type_=SwitchAttributeList,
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

    async def get_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SwitchAttribute]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SwitchAttribute]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute/{encode_path_param(attribute_key)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SwitchAttribute,
                    parse_obj_as(
                        type_=SwitchAttribute,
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

    async def post_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key_: str,
        *,
        attribute_key: str,
        value: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key_ : str
            key {attribute-key}

        attribute_key : str
            the key in a map of attributes

        value : str
            the value of attribute-key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute/{encode_path_param(attribute_key_)}",
            method="POST",
            json={
                "attribute-key": attribute_key,
                "value": value,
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

    async def delete_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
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

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/switch/{encode_path_param(switch_id)}/attribute/{encode_path_param(attribute_key)}",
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
