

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
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.device_guid import DeviceGuid
from ..types.en_ocean_bridge_direction import EnOceanBridgeDirection
from ..types.en_ocean_configuration import EnOceanConfiguration
from ..types.en_ocean_eur_id import EnOceanEurId
from ..types.en_ocean_scan_result import EnOceanScanResult
from ..types.en_ocean_service_device import EnOceanServiceDevice
from ..types.en_ocean_status import EnOceanStatus
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from ..types.service_device_creation_info_device_guid import ServiceDeviceCreationInfoDeviceGuid
from ..types.service_device_guid import ServiceDeviceGuid
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEnOceanServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def services_enocean_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnOceanConfiguration]:
        """
        Get EnOcean configuration, which holds information about the enOcean repeater setting.

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanConfiguration]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanConfiguration,
                    parse_obj_as(
                        type_=EnOceanConfiguration,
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

    def services_enocean_config_put(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnOceanConfiguration]:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanConfiguration]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanConfiguration,
                    parse_obj_as(
                        type_=EnOceanConfiguration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_enocean_config_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Reset EnOcean configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def services_enocean_config_patch(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnOceanConfiguration]:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanConfiguration]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="PATCH",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanConfiguration,
                    parse_obj_as(
                        type_=EnOceanConfiguration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_enocean_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[EnOceanServiceDevice]]:
        """
        Get all En0cean service devices

        [EnOcean - Sustainable IoT](https://www.enocean.com/en/)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[EnOceanServiceDevice]]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/devices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EnOceanServiceDevice],
                    parse_obj_as(
                        type_=typing.List[EnOceanServiceDevice],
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

    def services_enocean_devices_post(
        self,
        *,
        product_guid: ProductGuid,
        eur_id: typing.Optional[EnOceanEurId] = OMIT,
        device_guid: typing.Optional[ServiceDeviceCreationInfoDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnOceanServiceDevice]:
        """
        Create a new EnOcean service device.
        Currently up to 30 EnOcean Radio Ids can be paired.
        See the /services/enocean/status endpoint for more information.
        You will get a 400 response if you try to pair more than 30 devices.

        Parameters
        ----------
        product_guid : ProductGuid

        eur_id : typing.Optional[EnOceanEurId]

        device_guid : typing.Optional[ServiceDeviceCreationInfoDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanServiceDevice]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/devices",
            method="POST",
            json={
                "eurId": eur_id,
                "deviceGuid": convert_and_respect_annotation_metadata(
                    object_=device_guid,
                    annotation=typing.Optional[ServiceDeviceCreationInfoDeviceGuid],
                    direction="write",
                ),
                "productGuid": product_guid,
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
                    EnOceanServiceDevice,
                    parse_obj_as(
                        type_=EnOceanServiceDevice,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_enocean_devices_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete all EnOcean Service

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/devices",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def services_enocean_devices_id_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnOceanServiceDevice]:
        """
        Get individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanServiceDevice]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanServiceDevice,
                    parse_obj_as(
                        type_=EnOceanServiceDevice,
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

    def services_enocean_device_put(
        self,
        service_device_guid_: str,
        *,
        bridge_direction: EnOceanBridgeDirection,
        eur_id: EnOceanEurId,
        product_guid: ProductGuid,
        service_device_guid: ServiceDeviceGuid,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        last_seen: typing.Optional[dt.datetime] = OMIT,
        signal_strength: typing.Optional[float] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Update enocean device

        With the configuration "orientation", the enOcean device's orientation can be set.

        Possible orientation values are:
        * `"auto"`
        * `"clockwise0"`
        * `"clockwise90"`
        * `"clockwise180"`
        * `"clockwise270"`

        Parameters
        ----------
        service_device_guid_ : str
            A virtual device guid.

        bridge_direction : EnOceanBridgeDirection

        eur_id : EnOceanEurId

        product_guid : ProductGuid

        service_device_guid : ServiceDeviceGuid

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration of the EnOcean service device.

        last_seen : typing.Optional[dt.datetime]
            Last time the device was seen

        signal_strength : typing.Optional[float]
            Signal strength of the EnOcean device

        device_guid : typing.Optional[DeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid_)}",
            method="PUT",
            json={
                "bridgeDirection": bridge_direction,
                "config": config,
                "eurId": eur_id,
                "lastSeen": last_seen,
                "signalStrength": signal_strength,
                "deviceGuid": device_guid,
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

    def services_enocean_devices_id_delete(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def services_enocean_devices_id_config_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Get individual enOcean service device custom configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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

    def services_enocean_device_config_put(
        self,
        service_device_guid: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnOceanServiceDevice]:
        """
        Update enocean device configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanServiceDevice]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}/config",
            method="PUT",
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
                    EnOceanServiceDevice,
                    parse_obj_as(
                        type_=EnOceanServiceDevice,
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

    def services_enocean_scan_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[EnOceanScanResult]]:
        """
        Get results of scan procedure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[EnOceanScanResult]]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/scan",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EnOceanScanResult],
                    parse_obj_as(
                        type_=typing.List[EnOceanScanResult],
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

    def services_enocean_scan_post(
        self, *, duration: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseItem]:
        """
        Initiate scan procedure for enocean teach-in devices

        The request body contains the scan duration in seconds.

        The minimum scan duration is 15 seconds.

        Parameters
        ----------
        duration : typing.Optional[int]
            Duration of the scan in seconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/scan",
            method="POST",
            json={
                "duration": duration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_enocean_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnOceanStatus]:
        """
        Get EnOcean status

        If the EnOcean module has been found, it's 200 "health": "ok".
        Otherwise the EnOcean endpoint is deactivated and the response is 404.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnOceanStatus]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/enocean/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanStatus,
                    parse_obj_as(
                        type_=EnOceanStatus,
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


class AsyncRawEnOceanServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def services_enocean_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnOceanConfiguration]:
        """
        Get EnOcean configuration, which holds information about the enOcean repeater setting.

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanConfiguration]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanConfiguration,
                    parse_obj_as(
                        type_=EnOceanConfiguration,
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

    async def services_enocean_config_put(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnOceanConfiguration]:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanConfiguration]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanConfiguration,
                    parse_obj_as(
                        type_=EnOceanConfiguration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_enocean_config_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Reset EnOcean configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def services_enocean_config_patch(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnOceanConfiguration]:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanConfiguration]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/configuration",
            method="PATCH",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanConfiguration,
                    parse_obj_as(
                        type_=EnOceanConfiguration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_enocean_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[EnOceanServiceDevice]]:
        """
        Get all En0cean service devices

        [EnOcean - Sustainable IoT](https://www.enocean.com/en/)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[EnOceanServiceDevice]]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/devices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EnOceanServiceDevice],
                    parse_obj_as(
                        type_=typing.List[EnOceanServiceDevice],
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

    async def services_enocean_devices_post(
        self,
        *,
        product_guid: ProductGuid,
        eur_id: typing.Optional[EnOceanEurId] = OMIT,
        device_guid: typing.Optional[ServiceDeviceCreationInfoDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnOceanServiceDevice]:
        """
        Create a new EnOcean service device.
        Currently up to 30 EnOcean Radio Ids can be paired.
        See the /services/enocean/status endpoint for more information.
        You will get a 400 response if you try to pair more than 30 devices.

        Parameters
        ----------
        product_guid : ProductGuid

        eur_id : typing.Optional[EnOceanEurId]

        device_guid : typing.Optional[ServiceDeviceCreationInfoDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanServiceDevice]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/devices",
            method="POST",
            json={
                "eurId": eur_id,
                "deviceGuid": convert_and_respect_annotation_metadata(
                    object_=device_guid,
                    annotation=typing.Optional[ServiceDeviceCreationInfoDeviceGuid],
                    direction="write",
                ),
                "productGuid": product_guid,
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
                    EnOceanServiceDevice,
                    parse_obj_as(
                        type_=EnOceanServiceDevice,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_enocean_devices_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete all EnOcean Service

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/devices",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def services_enocean_devices_id_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnOceanServiceDevice]:
        """
        Get individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanServiceDevice]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanServiceDevice,
                    parse_obj_as(
                        type_=EnOceanServiceDevice,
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

    async def services_enocean_device_put(
        self,
        service_device_guid_: str,
        *,
        bridge_direction: EnOceanBridgeDirection,
        eur_id: EnOceanEurId,
        product_guid: ProductGuid,
        service_device_guid: ServiceDeviceGuid,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        last_seen: typing.Optional[dt.datetime] = OMIT,
        signal_strength: typing.Optional[float] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Update enocean device

        With the configuration "orientation", the enOcean device's orientation can be set.

        Possible orientation values are:
        * `"auto"`
        * `"clockwise0"`
        * `"clockwise90"`
        * `"clockwise180"`
        * `"clockwise270"`

        Parameters
        ----------
        service_device_guid_ : str
            A virtual device guid.

        bridge_direction : EnOceanBridgeDirection

        eur_id : EnOceanEurId

        product_guid : ProductGuid

        service_device_guid : ServiceDeviceGuid

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration of the EnOcean service device.

        last_seen : typing.Optional[dt.datetime]
            Last time the device was seen

        signal_strength : typing.Optional[float]
            Signal strength of the EnOcean device

        device_guid : typing.Optional[DeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid_)}",
            method="PUT",
            json={
                "bridgeDirection": bridge_direction,
                "config": config,
                "eurId": eur_id,
                "lastSeen": last_seen,
                "signalStrength": signal_strength,
                "deviceGuid": device_guid,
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

    async def services_enocean_devices_id_delete(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def services_enocean_devices_id_config_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Get individual enOcean service device custom configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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

    async def services_enocean_device_config_put(
        self,
        service_device_guid: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnOceanServiceDevice]:
        """
        Update enocean device configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanServiceDevice]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/enocean/devices/{encode_path_param(service_device_guid)}/config",
            method="PUT",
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
                    EnOceanServiceDevice,
                    parse_obj_as(
                        type_=EnOceanServiceDevice,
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

    async def services_enocean_scan_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[EnOceanScanResult]]:
        """
        Get results of scan procedure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[EnOceanScanResult]]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/scan",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EnOceanScanResult],
                    parse_obj_as(
                        type_=typing.List[EnOceanScanResult],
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

    async def services_enocean_scan_post(
        self, *, duration: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Initiate scan procedure for enocean teach-in devices

        The request body contains the scan duration in seconds.

        The minimum scan duration is 15 seconds.

        Parameters
        ----------
        duration : typing.Optional[int]
            Duration of the scan in seconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/scan",
            method="POST",
            json={
                "duration": duration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_enocean_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnOceanStatus]:
        """
        Get EnOcean status

        If the EnOcean module has been found, it's 200 "health": "ok".
        Otherwise the EnOcean endpoint is deactivated and the response is 404.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnOceanStatus]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/enocean/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnOceanStatus,
                    parse_obj_as(
                        type_=EnOceanStatus,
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
