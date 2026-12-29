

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.arp_protocol_hardware_id import ArpProtocolHardwareId
from ..types.dhcp_options import DhcpOptions
from ..types.interface import Interface
from ..types.interface_configuration import InterfaceConfiguration
from ..types.interface_configuration_dhcp_overrides import InterfaceConfigurationDhcpOverrides
from ..types.interfaces import Interfaces
from ..types.ip_addresses import IpAddresses
from ..types.kinds import Kinds
from ..types.modes import Modes
from ..types.problem import Problem
from ..types.state import State
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInterfacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_interfaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Interfaces]:
        """
        Returns a list of all available interfaces

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Interfaces]
            Information about interfaces
        """
        _response = self._client_wrapper.httpx_client.request(
            "interfaces",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Interfaces,
                    parse_obj_as(
                        type_=Interfaces,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def create_interface(
        self,
        *,
        name: str,
        hardware_address: typing.Optional[str] = OMIT,
        link: typing.Optional[bool] = OMIT,
        disabled: typing.Optional[bool] = OMIT,
        kind: typing.Optional[Kinds] = OMIT,
        mode: typing.Optional[Modes] = OMIT,
        ip_forwarding: typing.Optional[bool] = OMIT,
        arp_type: typing.Optional[ArpProtocolHardwareId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Creating an new interface

        Parameters
        ----------
        name : str
            The name of the interface

        hardware_address : typing.Optional[str]
            The hardware address of the interface. For ethernet based networks, the hardware address may be referred to as the mac address.

        link : typing.Optional[bool]
            Boolean that describes the current link status of an interface

        disabled : typing.Optional[bool]
            Boolean that determines the current status of an interface

        kind : typing.Optional[Kinds]

        mode : typing.Optional[Modes]

        ip_forwarding : typing.Optional[bool]
            Enables ip forwarding for network interface

        arp_type : typing.Optional[ArpProtocolHardwareId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "interfaces",
            method="POST",
            json={
                "name": name,
                "hardwareAddress": hardware_address,
                "link": link,
                "disabled": disabled,
                "kind": kind,
                "mode": mode,
                "ipForwarding": ip_forwarding,
                "arpType": arp_type,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def get_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Interface]:
        """
        Returns base information of an interface defined by the given interface name

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Interface]
            Interface information and IPv4/IPv6 configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Interface,
                    parse_obj_as(
                        type_=Interface,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def update_interface(
        self,
        interface_name: str,
        *,
        name: str,
        hardware_address: typing.Optional[str] = OMIT,
        link: typing.Optional[bool] = OMIT,
        disabled: typing.Optional[bool] = OMIT,
        kind: typing.Optional[Kinds] = OMIT,
        mode: typing.Optional[Modes] = OMIT,
        ip_forwarding: typing.Optional[bool] = OMIT,
        arp_type: typing.Optional[ArpProtocolHardwareId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updating an existing interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        name : str
            The name of the interface

        hardware_address : typing.Optional[str]
            The hardware address of the interface. For ethernet based networks, the hardware address may be referred to as the mac address.

        link : typing.Optional[bool]
            Boolean that describes the current link status of an interface

        disabled : typing.Optional[bool]
            Boolean that determines the current status of an interface

        kind : typing.Optional[Kinds]

        mode : typing.Optional[Modes]

        ip_forwarding : typing.Optional[bool]
            Enables ip forwarding for network interface

        arp_type : typing.Optional[ArpProtocolHardwareId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}",
            method="PUT",
            json={
                "name": name,
                "hardwareAddress": hardware_address,
                "link": link,
                "disabled": disabled,
                "kind": kind,
                "mode": mode,
                "ipForwarding": ip_forwarding,
                "arpType": arp_type,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def delete_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}",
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
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def get_interface_state(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[State]:
        """
        Returns multiple network states like e.g. traffic, dns servers, transfer rate

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[State]
            Network state
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/state",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    State,
                    parse_obj_as(
                        type_=State,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def list_interface_addresses(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IpAddresses]:
        """
        Get the list of active ip addresses of the interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IpAddresses]
            List of addresses
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/addresses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IpAddresses,
                    parse_obj_as(
                        type_=IpAddresses,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def get_interface_configuration(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InterfaceConfiguration]:
        """
        Get the configuration of an specific interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InterfaceConfiguration]
            Configuration of the interface
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/configuration",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InterfaceConfiguration,
                    parse_obj_as(
                        type_=InterfaceConfiguration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def update_interface_configuration(
        self,
        interface_name: str,
        *,
        disabled: typing.Optional[bool] = OMIT,
        dhcp4: typing.Optional[bool] = OMIT,
        dhcp6: typing.Optional[bool] = OMIT,
        ipv4address: typing.Optional[typing.Sequence[str]] = OMIT,
        ipv6address: typing.Optional[typing.Sequence[str]] = OMIT,
        gateway4: typing.Optional[str] = OMIT,
        gateway6: typing.Optional[str] = OMIT,
        managed: typing.Optional[bool] = OMIT,
        dhcp_options: typing.Optional[DhcpOptions] = OMIT,
        dhcp_overrides: typing.Optional[InterfaceConfigurationDhcpOverrides] = OMIT,
        link_local_ipv4: typing.Optional[bool] = OMIT,
        mtu: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Change the interface configuration

        Parameters
        ----------
        interface_name : str
            Name of interface

        disabled : typing.Optional[bool]
            Boolean that describes if the interface should be disabled

        dhcp4 : typing.Optional[bool]
            Boolean that describes if IPv4 DHCP client should be enabled (not supported in mode 'accessPoint' )

        dhcp6 : typing.Optional[bool]
            Boolean that describes if IPv6 DHCP client should be enabled (not supported in mode 'accessPoint' )

        ipv4address : typing.Optional[typing.Sequence[str]]
            A list of static ipv4 addresses in CIDR notation

        ipv6address : typing.Optional[typing.Sequence[str]]
            A list of static ipv6 addresses in CIDR notation

        gateway4 : typing.Optional[str]
            Gateway to access the network over IPv4 (not supported in mode 'accessPoint' )

        gateway6 : typing.Optional[str]
            Gateway to access the network over IPv6 (not supported in mode 'accessPoint' )

        managed : typing.Optional[bool]
            Describes whether a network interfaces is managed or not. By default every network interface is not managed.

        dhcp_options : typing.Optional[DhcpOptions]

        dhcp_overrides : typing.Optional[InterfaceConfigurationDhcpOverrides]

        link_local_ipv4 : typing.Optional[bool]
            Set the link local configuration for ipv4 of the interface.
            With linkLocalIpv4=true, the interface gets an additional ip address in the range 169.254.0.0/16

        mtu : typing.Optional[int]
            Set the mtu size of the interface, changing mtu size requires reboot!
            Value is only valid, if no mtu is received from dhcp.
            If mtu should be changed when mtu value is provided by dhcp, dhcp override useMtu has to be set to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/configuration",
            method="PUT",
            json={
                "disabled": disabled,
                "dhcp4": dhcp4,
                "dhcp6": dhcp6,
                "ipv4Address": ipv4address,
                "ipv6Address": ipv6address,
                "gateway4": gateway4,
                "gateway6": gateway6,
                "managed": managed,
                "dhcpOptions": convert_and_respect_annotation_metadata(
                    object_=dhcp_options, annotation=DhcpOptions, direction="write"
                ),
                "dhcpOverrides": convert_and_respect_annotation_metadata(
                    object_=dhcp_overrides, annotation=InterfaceConfigurationDhcpOverrides, direction="write"
                ),
                "linkLocalIpv4": link_local_ipv4,
                "mtu": mtu,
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
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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


class AsyncRawInterfacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_interfaces(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Interfaces]:
        """
        Returns a list of all available interfaces

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Interfaces]
            Information about interfaces
        """
        _response = await self._client_wrapper.httpx_client.request(
            "interfaces",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Interfaces,
                    parse_obj_as(
                        type_=Interfaces,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def create_interface(
        self,
        *,
        name: str,
        hardware_address: typing.Optional[str] = OMIT,
        link: typing.Optional[bool] = OMIT,
        disabled: typing.Optional[bool] = OMIT,
        kind: typing.Optional[Kinds] = OMIT,
        mode: typing.Optional[Modes] = OMIT,
        ip_forwarding: typing.Optional[bool] = OMIT,
        arp_type: typing.Optional[ArpProtocolHardwareId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Creating an new interface

        Parameters
        ----------
        name : str
            The name of the interface

        hardware_address : typing.Optional[str]
            The hardware address of the interface. For ethernet based networks, the hardware address may be referred to as the mac address.

        link : typing.Optional[bool]
            Boolean that describes the current link status of an interface

        disabled : typing.Optional[bool]
            Boolean that determines the current status of an interface

        kind : typing.Optional[Kinds]

        mode : typing.Optional[Modes]

        ip_forwarding : typing.Optional[bool]
            Enables ip forwarding for network interface

        arp_type : typing.Optional[ArpProtocolHardwareId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "interfaces",
            method="POST",
            json={
                "name": name,
                "hardwareAddress": hardware_address,
                "link": link,
                "disabled": disabled,
                "kind": kind,
                "mode": mode,
                "ipForwarding": ip_forwarding,
                "arpType": arp_type,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def get_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Interface]:
        """
        Returns base information of an interface defined by the given interface name

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Interface]
            Interface information and IPv4/IPv6 configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Interface,
                    parse_obj_as(
                        type_=Interface,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def update_interface(
        self,
        interface_name: str,
        *,
        name: str,
        hardware_address: typing.Optional[str] = OMIT,
        link: typing.Optional[bool] = OMIT,
        disabled: typing.Optional[bool] = OMIT,
        kind: typing.Optional[Kinds] = OMIT,
        mode: typing.Optional[Modes] = OMIT,
        ip_forwarding: typing.Optional[bool] = OMIT,
        arp_type: typing.Optional[ArpProtocolHardwareId] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updating an existing interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        name : str
            The name of the interface

        hardware_address : typing.Optional[str]
            The hardware address of the interface. For ethernet based networks, the hardware address may be referred to as the mac address.

        link : typing.Optional[bool]
            Boolean that describes the current link status of an interface

        disabled : typing.Optional[bool]
            Boolean that determines the current status of an interface

        kind : typing.Optional[Kinds]

        mode : typing.Optional[Modes]

        ip_forwarding : typing.Optional[bool]
            Enables ip forwarding for network interface

        arp_type : typing.Optional[ArpProtocolHardwareId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}",
            method="PUT",
            json={
                "name": name,
                "hardwareAddress": hardware_address,
                "link": link,
                "disabled": disabled,
                "kind": kind,
                "mode": mode,
                "ipForwarding": ip_forwarding,
                "arpType": arp_type,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def delete_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}",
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
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def get_interface_state(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[State]:
        """
        Returns multiple network states like e.g. traffic, dns servers, transfer rate

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[State]
            Network state
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/state",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    State,
                    parse_obj_as(
                        type_=State,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def list_interface_addresses(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IpAddresses]:
        """
        Get the list of active ip addresses of the interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IpAddresses]
            List of addresses
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/addresses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IpAddresses,
                    parse_obj_as(
                        type_=IpAddresses,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def get_interface_configuration(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InterfaceConfiguration]:
        """
        Get the configuration of an specific interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InterfaceConfiguration]
            Configuration of the interface
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/configuration",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InterfaceConfiguration,
                    parse_obj_as(
                        type_=InterfaceConfiguration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def update_interface_configuration(
        self,
        interface_name: str,
        *,
        disabled: typing.Optional[bool] = OMIT,
        dhcp4: typing.Optional[bool] = OMIT,
        dhcp6: typing.Optional[bool] = OMIT,
        ipv4address: typing.Optional[typing.Sequence[str]] = OMIT,
        ipv6address: typing.Optional[typing.Sequence[str]] = OMIT,
        gateway4: typing.Optional[str] = OMIT,
        gateway6: typing.Optional[str] = OMIT,
        managed: typing.Optional[bool] = OMIT,
        dhcp_options: typing.Optional[DhcpOptions] = OMIT,
        dhcp_overrides: typing.Optional[InterfaceConfigurationDhcpOverrides] = OMIT,
        link_local_ipv4: typing.Optional[bool] = OMIT,
        mtu: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Change the interface configuration

        Parameters
        ----------
        interface_name : str
            Name of interface

        disabled : typing.Optional[bool]
            Boolean that describes if the interface should be disabled

        dhcp4 : typing.Optional[bool]
            Boolean that describes if IPv4 DHCP client should be enabled (not supported in mode 'accessPoint' )

        dhcp6 : typing.Optional[bool]
            Boolean that describes if IPv6 DHCP client should be enabled (not supported in mode 'accessPoint' )

        ipv4address : typing.Optional[typing.Sequence[str]]
            A list of static ipv4 addresses in CIDR notation

        ipv6address : typing.Optional[typing.Sequence[str]]
            A list of static ipv6 addresses in CIDR notation

        gateway4 : typing.Optional[str]
            Gateway to access the network over IPv4 (not supported in mode 'accessPoint' )

        gateway6 : typing.Optional[str]
            Gateway to access the network over IPv6 (not supported in mode 'accessPoint' )

        managed : typing.Optional[bool]
            Describes whether a network interfaces is managed or not. By default every network interface is not managed.

        dhcp_options : typing.Optional[DhcpOptions]

        dhcp_overrides : typing.Optional[InterfaceConfigurationDhcpOverrides]

        link_local_ipv4 : typing.Optional[bool]
            Set the link local configuration for ipv4 of the interface.
            With linkLocalIpv4=true, the interface gets an additional ip address in the range 169.254.0.0/16

        mtu : typing.Optional[int]
            Set the mtu size of the interface, changing mtu size requires reboot!
            Value is only valid, if no mtu is received from dhcp.
            If mtu should be changed when mtu value is provided by dhcp, dhcp override useMtu has to be set to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interfaces/{encode_path_param(interface_name)}/configuration",
            method="PUT",
            json={
                "disabled": disabled,
                "dhcp4": dhcp4,
                "dhcp6": dhcp6,
                "ipv4Address": ipv4address,
                "ipv6Address": ipv6address,
                "gateway4": gateway4,
                "gateway6": gateway6,
                "managed": managed,
                "dhcpOptions": convert_and_respect_annotation_metadata(
                    object_=dhcp_options, annotation=DhcpOptions, direction="write"
                ),
                "dhcpOverrides": convert_and_respect_annotation_metadata(
                    object_=dhcp_overrides, annotation=InterfaceConfigurationDhcpOverrides, direction="write"
                ),
                "linkLocalIpv4": link_local_ipv4,
                "mtu": mtu,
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
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
