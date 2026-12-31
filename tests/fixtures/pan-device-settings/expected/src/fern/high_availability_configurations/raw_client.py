

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.generic_error import GenericError
from ..types.ha_configurations import HaConfigurations
from ..types.ha_configurations_autocomplete import HaConfigurationsAutocomplete
from ..types.ha_configurations_group import HaConfigurationsGroup
from ..types.ha_configurations_interface import HaConfigurationsInterface
from .types.autocomplete_ha_gateways_request_interface_type import AutocompleteHaGatewaysRequestInterfaceType
from .types.autocomplete_ha_netmasks_request_interface_type import AutocompleteHaNetmasksRequestInterfaceType
from .types.autocomplete_ha_ports_request_interface_type import AutocompleteHaPortsRequestInterfaceType
from .types.autocomplete_haip_addresses_request_interface_type import AutocompleteHaipAddressesRequestInterfaceType
from .types.delete_ha_configuration_response import DeleteHaConfigurationResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawHighAvailabilityConfigurationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HaConfigurations]:
        """
        Retrieve high availability configuration for a device.

        Parameters
        ----------
        device : str
            Device ID (numeric only)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurations]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="GET",
            params={
                "device": device,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurations,
                    parse_obj_as(
                        type_=HaConfigurations,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def create_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HaConfigurations]:
        """
        Create high availability configuration for a device.

        Parameters
        ----------
        interface : HaConfigurationsInterface

        group : HaConfigurationsGroup

        device : typing.Optional[str]
            Device ID (numeric only)

        enabled : typing.Optional[bool]

        location : typing.Optional[str]
            Location identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurations]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="POST",
            json={
                "device": device,
                "enabled": enabled,
                "location": location,
                "interface": convert_and_respect_annotation_metadata(
                    object_=interface, annotation=HaConfigurationsInterface, direction="write"
                ),
                "group": convert_and_respect_annotation_metadata(
                    object_=group, annotation=HaConfigurationsGroup, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurations,
                    parse_obj_as(
                        type_=HaConfigurations,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def update_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HaConfigurations]:
        """
        Update high availability configuration for a device.

        Parameters
        ----------
        interface : HaConfigurationsInterface

        group : HaConfigurationsGroup

        device : typing.Optional[str]
            Device ID (numeric only)

        enabled : typing.Optional[bool]

        location : typing.Optional[str]
            Location identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurations]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="PUT",
            json={
                "device": device,
                "enabled": enabled,
                "location": location,
                "interface": convert_and_respect_annotation_metadata(
                    object_=interface, annotation=HaConfigurationsInterface, direction="write"
                ),
                "group": convert_and_respect_annotation_metadata(
                    object_=group, annotation=HaConfigurationsGroup, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurations,
                    parse_obj_as(
                        type_=HaConfigurations,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def delete_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteHaConfigurationResponse]:
        """
        Delete high availability configuration for a device.

        Parameters
        ----------
        device : str
            Device ID (numeric only)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteHaConfigurationResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="DELETE",
            params={
                "device": device,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteHaConfigurationResponse,
                    parse_obj_as(
                        type_=DeleteHaConfigurationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def autocomplete_ha_ports(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaPortsRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available port options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaPortsRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations-ports",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def autocomplete_haip_addresses(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaipAddressesRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available IP address options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaipAddressesRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations-ip-addresses",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def autocomplete_ha_netmasks(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaNetmasksRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available netmask options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaNetmasksRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations-netmasks",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def autocomplete_ha_gateways(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaGatewaysRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available gateway options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaGatewaysRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "ha-configurations-gateways",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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


class AsyncRawHighAvailabilityConfigurationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HaConfigurations]:
        """
        Retrieve high availability configuration for a device.

        Parameters
        ----------
        device : str
            Device ID (numeric only)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurations]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="GET",
            params={
                "device": device,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurations,
                    parse_obj_as(
                        type_=HaConfigurations,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def create_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HaConfigurations]:
        """
        Create high availability configuration for a device.

        Parameters
        ----------
        interface : HaConfigurationsInterface

        group : HaConfigurationsGroup

        device : typing.Optional[str]
            Device ID (numeric only)

        enabled : typing.Optional[bool]

        location : typing.Optional[str]
            Location identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurations]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="POST",
            json={
                "device": device,
                "enabled": enabled,
                "location": location,
                "interface": convert_and_respect_annotation_metadata(
                    object_=interface, annotation=HaConfigurationsInterface, direction="write"
                ),
                "group": convert_and_respect_annotation_metadata(
                    object_=group, annotation=HaConfigurationsGroup, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurations,
                    parse_obj_as(
                        type_=HaConfigurations,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def update_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HaConfigurations]:
        """
        Update high availability configuration for a device.

        Parameters
        ----------
        interface : HaConfigurationsInterface

        group : HaConfigurationsGroup

        device : typing.Optional[str]
            Device ID (numeric only)

        enabled : typing.Optional[bool]

        location : typing.Optional[str]
            Location identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurations]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="PUT",
            json={
                "device": device,
                "enabled": enabled,
                "location": location,
                "interface": convert_and_respect_annotation_metadata(
                    object_=interface, annotation=HaConfigurationsInterface, direction="write"
                ),
                "group": convert_and_respect_annotation_metadata(
                    object_=group, annotation=HaConfigurationsGroup, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurations,
                    parse_obj_as(
                        type_=HaConfigurations,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def delete_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteHaConfigurationResponse]:
        """
        Delete high availability configuration for a device.

        Parameters
        ----------
        device : str
            Device ID (numeric only)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteHaConfigurationResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations",
            method="DELETE",
            params={
                "device": device,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteHaConfigurationResponse,
                    parse_obj_as(
                        type_=DeleteHaConfigurationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def autocomplete_ha_ports(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaPortsRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available port options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaPortsRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations-ports",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def autocomplete_haip_addresses(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaipAddressesRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available IP address options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaipAddressesRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations-ip-addresses",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def autocomplete_ha_netmasks(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaNetmasksRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available netmask options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaNetmasksRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations-netmasks",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def autocomplete_ha_gateways(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaGatewaysRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HaConfigurationsAutocomplete]:
        """
        Get available gateway options for HA configuration.

        Parameters
        ----------
        device_id : str
            Device ID

        interface_type : AutocompleteHaGatewaysRequestInterfaceType
            HA interface type

        limit : typing.Optional[int]
            The maximum number of results per page

        offset : typing.Optional[int]
            The offset into the list of results returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HaConfigurationsAutocomplete]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ha-configurations-gateways",
            method="GET",
            params={
                "device_id": device_id,
                "interface_type": interface_type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HaConfigurationsAutocomplete,
                    parse_obj_as(
                        type_=HaConfigurationsAutocomplete,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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
