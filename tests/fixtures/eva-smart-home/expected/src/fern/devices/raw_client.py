

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from ..types.measurement_response import MeasurementResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def scan_for_devices(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/scan",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def cancel_device_scan(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/cancelScan",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def scan_dimmer_remote(
        self,
        home_id: str,
        dimmer_device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        dimmer_device_id : str
            Eva dimmer device identifier as named by the app route.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(dimmer_device_id)}/scanDimmerRemote",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def set_device_attribute(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Primary device-control route used by the current Home Assistant
        integration. Attribute names and values are device-specific; discover
        them from the attributes array in GET /homes/{homeId}. Observed dimmer
        names include on and dimLevel. This route changes the live device state.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/{encode_path_param(attribute)}/{encode_path_param(value)}",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def delete_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}",
            method="DELETE",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def update_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def set_device_attribute_fallback(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Fallback route used when the primary POST route returns HTTP 404 or 405.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/{encode_path_param(attribute)}/{encode_path_param(value)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def create_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/doorLockAccesses",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def delete_door_lock_access(
        self, home_id: str, device_id: str, access_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionResponse]:
        """
        Destructive door-lock access operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/doorLockAccesses/{encode_path_param(access_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def update_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        access_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/doorLockAccesses/{encode_path_param(access_id)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def get_measurements(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MeasurementResponse]:
        """
        The app method supplies additional query values; their names and semantics are not fully confirmed yet.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasurementResponse]
            Measurement payload.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/attributes/measurements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasurementResponse,
                    parse_obj_as(
                        type_=MeasurementResponse,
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

    def identify_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/identify",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def update_device_software(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/updateSoftware",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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


class AsyncRawDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def scan_for_devices(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/scan",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def cancel_device_scan(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/cancelScan",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def scan_dimmer_remote(
        self,
        home_id: str,
        dimmer_device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        dimmer_device_id : str
            Eva dimmer device identifier as named by the app route.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(dimmer_device_id)}/scanDimmerRemote",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def set_device_attribute(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Primary device-control route used by the current Home Assistant
        integration. Attribute names and values are device-specific; discover
        them from the attributes array in GET /homes/{homeId}. Observed dimmer
        names include on and dimLevel. This route changes the live device state.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/{encode_path_param(attribute)}/{encode_path_param(value)}",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def delete_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}",
            method="DELETE",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def update_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def set_device_attribute_fallback(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Fallback route used when the primary POST route returns HTTP 404 or 405.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/{encode_path_param(attribute)}/{encode_path_param(value)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def create_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/doorLockAccesses",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def delete_door_lock_access(
        self, home_id: str, device_id: str, access_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Destructive door-lock access operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/doorLockAccesses/{encode_path_param(access_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def update_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        access_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/attributes/doorLockAccesses/{encode_path_param(access_id)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def get_measurements(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MeasurementResponse]:
        """
        The app method supplies additional query values; their names and semantics are not fully confirmed yet.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasurementResponse]
            Measurement payload.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/attributes/measurements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasurementResponse,
                    parse_obj_as(
                        type_=MeasurementResponse,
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

    async def identify_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/identify",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def update_device_software(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/devices/{encode_path_param(device_id)}/updateSoftware",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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
