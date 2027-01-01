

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.characteristic import Characteristic
from ..types.characteristic_value import CharacteristicValue
from ..types.device_guid import DeviceGuid
from ..types.device_info import DeviceInfo
from ..types.display_name import DisplayName
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from .types.devices_functions_id_get_response import DevicesFunctionsIdGetResponse
from .types.devices_id_get_response import DevicesIdGetResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get(
        self, *, connection: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[DeviceInfo]]:
        """
        Get a list of all available devices.

        A device is controlled by its characteristics. Each characteristic consists of an `identifier`, the current `value` and a corresponding `type`.

        Further information about how to request possible values (ranges), enum cases and more can be found in the `/products` endpoint description.

        ## Devices
        A device in the context of an SERIES 64-IPM is defined as a generic container of atomic characteristics tied to a product.
        It does not necessarily have to be attached to a physical device.
        Attachement to a physical device is always realized through the linkage to a service device.
        For more information about service devices please refer to the API: Services section.

        A device can be used to drive the automation system of the SERIES 64-IPM device.
        For more information please refer to the API: ELTAKO Basic Automation section.
        At the root level a device consists of three elements:
        - `deviceGuid` is used to globally identify the device.
        - `productGuid` describes the structure of a device along with the required characteristics. For more information please refer to the `/products` endpoint.
        - `displayName` MAY be used to identify the device with a human-readable string.

        Multiple automations or service devices MAY be related to a single device entity.
        In addition to these elements, a device consists of characteristics that are divided into the categories `Infos`, `Settings` and `Functions`.

        ### Characteristics
        A characteristic describes an atomic partial functionality of a device. Characteristics can be of type number (Integers or floating point numbers (signed and unsigned)) or enumeration.
        Booleans are represented as enumerations to ensure extensibility.
        Other characteristic types MAY be included in future versions of this API.
        In addition, each characteristic contains an identifier and a value field.
        The identifier field can be used in combination with the product database (please refer to the API: Products section of this documentation to obtain meta information such as valid ranges, unit description, default values or enumeration values).
        The value property contains the characteristic type specific value of the characteristic.
        It can be of type string for enumeration typed characteristics or number for number typed characteristics.

        #### Functions
        Function characteristics represent the core functionality of the device. They MAY be read only.

        #### Infos
        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        #### Settings
        Some devices can be configured.
        Setting characteristics configure the behavior of a device.
        They MUST always be editable.
        Possible options (like min and max values) appear in this list and can be altered.

        Parameters
        ----------
        connection : str
            The status of network connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DeviceInfo]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "devices",
            method="GET",
            headers={
                "Connection": str(connection) if connection is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DeviceInfo],
                    parse_obj_as(
                        type_=typing.List[DeviceInfo],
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

    def post_devices(
        self,
        *,
        product_guid: ProductGuid,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        display_name: typing.Optional[DisplayName] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeviceInfo]:
        """
        Add a new device

        Parameters
        ----------
        product_guid : ProductGuid

        device_guid : typing.Optional[DeviceGuid]

        display_name : typing.Optional[DisplayName]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeviceInfo]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "devices",
            method="POST",
            json={
                "deviceGuid": device_guid,
                "displayName": display_name,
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
                    DeviceInfo,
                    parse_obj_as(
                        type_=DeviceInfo,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_devices(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[ResponseItem]:
        """
        Delete all devices that are not linked to a service device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "devices",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def id_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DevicesIdGetResponse]:
        """
        Get a specific device by its `deviceGuid`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DevicesIdGetResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DevicesIdGetResponse,
                    parse_obj_as(
                        type_=DevicesIdGetResponse,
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

    def id_put(
        self,
        device_guid: str,
        *,
        device_info: typing.Optional[DeviceInfo] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Update a device by its `deviceGuid`.

        For changing the properties of a device, all fields have to be provided.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        device_info : typing.Optional[DeviceInfo]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}",
            method="PUT",
            json={
                "DeviceInfo": convert_and_respect_annotation_metadata(
                    object_=device_info, annotation=DeviceInfo, direction="write"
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

    def delete_devices_device_guid(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a device.
        This is only possible, if the device is not linked to a service device.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def functions_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Characteristic]]:
        """
        Get a list of all available device functions.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        These functions are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Characteristic]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Characteristic],
                    parse_obj_as(
                        type_=typing.List[Characteristic],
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

    def functions_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Update all functions of a specific device by it's `deviceGuid`.

        All required function characteristics MUST be given for the entire device according to the provided productGuid specification found within the product database.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Characteristic], direction="write"
            ),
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

    def functions_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DevicesFunctionsIdGetResponse]:
        """
        Get a specific device function by its `deviceGuid` and `identifier`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DevicesFunctionsIdGetResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions/{encode_path_param(identifier)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DevicesFunctionsIdGetResponse,
                    parse_obj_as(
                        type_=DevicesFunctionsIdGetResponse,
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

    def functions_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Update a specific device function by its `deviceGuid` and `identifier`.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions/{encode_path_param(identifier_)}",
            method="PUT",
            json={
                "identifier": identifier,
                "type": type,
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=CharacteristicValue, direction="write"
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

    def infos_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Characteristic]]:
        """
        Get a list of all available device information.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Characteristic]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/infos",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Characteristic],
                    parse_obj_as(
                        type_=typing.List[Characteristic],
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

    def infos_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Characteristic]:
        """
        Get a specific device information by its `deviceGuid` and `identifier`.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Characteristic]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/infos/{encode_path_param(identifier)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Characteristic,
                    parse_obj_as(
                        type_=Characteristic,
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

    def settings_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Characteristic]]:
        """
        Get a list of all available device settings.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        See `/devices` endpoint for details on `infos`, `settings` and `functions`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Characteristic]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Characteristic],
                    parse_obj_as(
                        type_=typing.List[Characteristic],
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

    def settings_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Update all settings of a specific device by it's `deviceGuid`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Characteristic], direction="write"
            ),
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def settings_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Characteristic]:
        """
        Get a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Characteristic]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings/{encode_path_param(identifier)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Characteristic,
                    parse_obj_as(
                        type_=Characteristic,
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

    def settings_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseItem]:
        """
        Update a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings/{encode_path_param(identifier_)}",
            method="PUT",
            json={
                "identifier": identifier,
                "type": type,
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=CharacteristicValue, direction="write"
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


class AsyncRawDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get(
        self, *, connection: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[DeviceInfo]]:
        """
        Get a list of all available devices.

        A device is controlled by its characteristics. Each characteristic consists of an `identifier`, the current `value` and a corresponding `type`.

        Further information about how to request possible values (ranges), enum cases and more can be found in the `/products` endpoint description.

        ## Devices
        A device in the context of an SERIES 64-IPM is defined as a generic container of atomic characteristics tied to a product.
        It does not necessarily have to be attached to a physical device.
        Attachement to a physical device is always realized through the linkage to a service device.
        For more information about service devices please refer to the API: Services section.

        A device can be used to drive the automation system of the SERIES 64-IPM device.
        For more information please refer to the API: ELTAKO Basic Automation section.
        At the root level a device consists of three elements:
        - `deviceGuid` is used to globally identify the device.
        - `productGuid` describes the structure of a device along with the required characteristics. For more information please refer to the `/products` endpoint.
        - `displayName` MAY be used to identify the device with a human-readable string.

        Multiple automations or service devices MAY be related to a single device entity.
        In addition to these elements, a device consists of characteristics that are divided into the categories `Infos`, `Settings` and `Functions`.

        ### Characteristics
        A characteristic describes an atomic partial functionality of a device. Characteristics can be of type number (Integers or floating point numbers (signed and unsigned)) or enumeration.
        Booleans are represented as enumerations to ensure extensibility.
        Other characteristic types MAY be included in future versions of this API.
        In addition, each characteristic contains an identifier and a value field.
        The identifier field can be used in combination with the product database (please refer to the API: Products section of this documentation to obtain meta information such as valid ranges, unit description, default values or enumeration values).
        The value property contains the characteristic type specific value of the characteristic.
        It can be of type string for enumeration typed characteristics or number for number typed characteristics.

        #### Functions
        Function characteristics represent the core functionality of the device. They MAY be read only.

        #### Infos
        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        #### Settings
        Some devices can be configured.
        Setting characteristics configure the behavior of a device.
        They MUST always be editable.
        Possible options (like min and max values) appear in this list and can be altered.

        Parameters
        ----------
        connection : str
            The status of network connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DeviceInfo]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "devices",
            method="GET",
            headers={
                "Connection": str(connection) if connection is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DeviceInfo],
                    parse_obj_as(
                        type_=typing.List[DeviceInfo],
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

    async def post_devices(
        self,
        *,
        product_guid: ProductGuid,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        display_name: typing.Optional[DisplayName] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeviceInfo]:
        """
        Add a new device

        Parameters
        ----------
        product_guid : ProductGuid

        device_guid : typing.Optional[DeviceGuid]

        display_name : typing.Optional[DisplayName]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeviceInfo]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "devices",
            method="POST",
            json={
                "deviceGuid": device_guid,
                "displayName": display_name,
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
                    DeviceInfo,
                    parse_obj_as(
                        type_=DeviceInfo,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_devices(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Delete all devices that are not linked to a service device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "devices",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def id_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DevicesIdGetResponse]:
        """
        Get a specific device by its `deviceGuid`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DevicesIdGetResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DevicesIdGetResponse,
                    parse_obj_as(
                        type_=DevicesIdGetResponse,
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

    async def id_put(
        self,
        device_guid: str,
        *,
        device_info: typing.Optional[DeviceInfo] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Update a device by its `deviceGuid`.

        For changing the properties of a device, all fields have to be provided.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        device_info : typing.Optional[DeviceInfo]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}",
            method="PUT",
            json={
                "DeviceInfo": convert_and_respect_annotation_metadata(
                    object_=device_info, annotation=DeviceInfo, direction="write"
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

    async def delete_devices_device_guid(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a device.
        This is only possible, if the device is not linked to a service device.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def functions_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Characteristic]]:
        """
        Get a list of all available device functions.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        These functions are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Characteristic]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Characteristic],
                    parse_obj_as(
                        type_=typing.List[Characteristic],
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

    async def functions_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Update all functions of a specific device by it's `deviceGuid`.

        All required function characteristics MUST be given for the entire device according to the provided productGuid specification found within the product database.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Characteristic], direction="write"
            ),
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

    async def functions_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DevicesFunctionsIdGetResponse]:
        """
        Get a specific device function by its `deviceGuid` and `identifier`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DevicesFunctionsIdGetResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions/{encode_path_param(identifier)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DevicesFunctionsIdGetResponse,
                    parse_obj_as(
                        type_=DevicesFunctionsIdGetResponse,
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

    async def functions_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Update a specific device function by its `deviceGuid` and `identifier`.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/functions/{encode_path_param(identifier_)}",
            method="PUT",
            json={
                "identifier": identifier,
                "type": type,
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=CharacteristicValue, direction="write"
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

    async def infos_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Characteristic]]:
        """
        Get a list of all available device information.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Characteristic]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/infos",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Characteristic],
                    parse_obj_as(
                        type_=typing.List[Characteristic],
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

    async def infos_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Characteristic]:
        """
        Get a specific device information by its `deviceGuid` and `identifier`.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Characteristic]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/infos/{encode_path_param(identifier)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Characteristic,
                    parse_obj_as(
                        type_=Characteristic,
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

    async def settings_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Characteristic]]:
        """
        Get a list of all available device settings.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        See `/devices` endpoint for details on `infos`, `settings` and `functions`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Characteristic]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Characteristic],
                    parse_obj_as(
                        type_=typing.List[Characteristic],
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

    async def settings_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Update all settings of a specific device by it's `deviceGuid`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Characteristic], direction="write"
            ),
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def settings_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Characteristic]:
        """
        Get a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Characteristic]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings/{encode_path_param(identifier)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Characteristic,
                    parse_obj_as(
                        type_=Characteristic,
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

    async def settings_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Update a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(device_guid)}/settings/{encode_path_param(identifier_)}",
            method="PUT",
            json={
                "identifier": identifier,
                "type": type,
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=CharacteristicValue, direction="write"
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
