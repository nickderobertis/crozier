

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
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.actuator_service_device import ActuatorServiceDevice
from ..types.device_guid import DeviceGuid
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from ..types.service_device_guid import ServiceDeviceGuid
from ..types.uuid_ import Uuid
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawActuatorServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def services_actuator_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ActuatorServiceDevice]]:
        """
        Get all actuator hardware configurations. This includes configurations that are currently blocked by active configurations. A hardware configuration becomes active by linking it to a device. Unlinking a device will make the associated hardware available again. The blockedBy field indicates which hardware configuration is blocking the current configuration. This can be used to deactivate the respective hardware configurations in order to activate the desired configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ActuatorServiceDevice]]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/actuator/devices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ActuatorServiceDevice],
                    parse_obj_as(
                        type_=typing.List[ActuatorServiceDevice],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    def services_actuator_devices_id_get(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActuatorServiceDevice]:
        """
        Get individual actuator service device

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActuatorServiceDevice]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActuatorServiceDevice,
                    parse_obj_as(
                        type_=ActuatorServiceDevice,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    def services_actuator_device_put(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid_)}",
            method="PUT",
            json={
                "available": available,
                "blockedBy": blocked_by,
                "description": description,
                "deviceGuid": device_guid,
                "hardwareConfigurationGuid": hardware_configuration_guid,
                "productGuid": product_guid,
                "serviceDeviceGuid": service_device_guid,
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
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    def services_actuator_device_delete(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseItem]:
        """
        Deactivate the hardware configuration. This will unlink the device and free its associated hardware resource.

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    def services_actuator_device_patch(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid_)}",
            method="PATCH",
            json={
                "available": available,
                "blockedBy": blocked_by,
                "description": description,
                "deviceGuid": device_guid,
                "hardwareConfigurationGuid": hardware_configuration_guid,
                "productGuid": product_guid,
                "serviceDeviceGuid": service_device_guid,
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
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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


class AsyncRawActuatorServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def services_actuator_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ActuatorServiceDevice]]:
        """
        Get all actuator hardware configurations. This includes configurations that are currently blocked by active configurations. A hardware configuration becomes active by linking it to a device. Unlinking a device will make the associated hardware available again. The blockedBy field indicates which hardware configuration is blocking the current configuration. This can be used to deactivate the respective hardware configurations in order to activate the desired configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ActuatorServiceDevice]]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/actuator/devices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ActuatorServiceDevice],
                    parse_obj_as(
                        type_=typing.List[ActuatorServiceDevice],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    async def services_actuator_devices_id_get(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActuatorServiceDevice]:
        """
        Get individual actuator service device

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActuatorServiceDevice]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActuatorServiceDevice,
                    parse_obj_as(
                        type_=ActuatorServiceDevice,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    async def services_actuator_device_put(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid_)}",
            method="PUT",
            json={
                "available": available,
                "blockedBy": blocked_by,
                "description": description,
                "deviceGuid": device_guid,
                "hardwareConfigurationGuid": hardware_configuration_guid,
                "productGuid": product_guid,
                "serviceDeviceGuid": service_device_guid,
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
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    async def services_actuator_device_delete(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Deactivate the hardware configuration. This will unlink the device and free its associated hardware resource.

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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

    async def services_actuator_device_patch(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/actuator/devices/{encode_path_param(hardware_configuration_guid_)}",
            method="PATCH",
            json={
                "available": available,
                "blockedBy": blocked_by,
                "description": description,
                "deviceGuid": device_guid,
                "hardwareConfigurationGuid": hardware_configuration_guid,
                "productGuid": product_guid,
                "serviceDeviceGuid": service_device_guid,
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
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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
