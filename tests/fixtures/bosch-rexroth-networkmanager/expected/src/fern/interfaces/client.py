

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.arp_protocol_hardware_id import ArpProtocolHardwareId
from ..types.dhcp_options import DhcpOptions
from ..types.interface import Interface
from ..types.interface_configuration import InterfaceConfiguration
from ..types.interface_configuration_dhcp_overrides import InterfaceConfigurationDhcpOverrides
from ..types.interfaces import Interfaces
from ..types.ip_addresses import IpAddresses
from ..types.kinds import Kinds
from ..types.modes import Modes
from ..types.state import State
from .raw_client import AsyncRawInterfacesClient, RawInterfacesClient


OMIT = typing.cast(typing.Any, ...)


class InterfacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInterfacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInterfacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInterfacesClient
        """
        return self._raw_client

    def list_interfaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> Interfaces:
        """
        Returns a list of all available interfaces

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interfaces
            Information about interfaces

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.list_interfaces()
        """
        _response = self._raw_client.list_interfaces(request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi, Kinds, Modes

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.create_interface(
            name="lan01",
            hardware_address="AA:BB:CC:DD:EE:FF",
            link=True,
            disabled=True,
            kind=Kinds.ETHERNET,
            mode=Modes.WIRED,
            ip_forwarding=False,
        )
        """
        _response = self._raw_client.create_interface(
            name=name,
            hardware_address=hardware_address,
            link=link,
            disabled=disabled,
            kind=kind,
            mode=mode,
            ip_forwarding=ip_forwarding,
            arp_type=arp_type,
            request_options=request_options,
        )
        return _response.data

    def get_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Interface:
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
        Interface
            Interface information and IPv4/IPv6 configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.get_interface(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.get_interface(interface_name, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi, Kinds, Modes

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.update_interface(
            interface_name="interfaceName",
            name="lan01",
            hardware_address="AA:BB:CC:DD:EE:FF",
            link=True,
            disabled=True,
            kind=Kinds.ETHERNET,
            mode=Modes.WIRED,
            ip_forwarding=False,
        )
        """
        _response = self._raw_client.update_interface(
            interface_name,
            name=name,
            hardware_address=hardware_address,
            link=link,
            disabled=disabled,
            kind=kind,
            mode=mode,
            ip_forwarding=ip_forwarding,
            arp_type=arp_type,
            request_options=request_options,
        )
        return _response.data

    def delete_interface(self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.delete_interface(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.delete_interface(interface_name, request_options=request_options)
        return _response.data

    def get_interface_state(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> State:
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
        State
            Network state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.get_interface_state(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.get_interface_state(interface_name, request_options=request_options)
        return _response.data

    def list_interface_addresses(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IpAddresses:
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
        IpAddresses
            List of addresses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.list_interface_addresses(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.list_interface_addresses(interface_name, request_options=request_options)
        return _response.data

    def get_interface_configuration(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InterfaceConfiguration:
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
        InterfaceConfiguration
            Configuration of the interface

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.get_interface_configuration(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.get_interface_configuration(interface_name, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import (
            DhcpIdentifiers,
            DhcpOptions,
            DhcpOverrides,
            FernApi,
            InterfaceConfigurationDhcpOverrides,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interfaces.update_interface_configuration(
            interface_name="interfaceName",
            dhcp4=True,
            dhcp6=True,
            ipv4address=["192.168.1.1/16"],
            ipv6address=["fec0::dedc:abcd/64"],
            gateway4="192.168.1.254",
            gateway6="fec0::dedc:1",
            managed=False,
            dhcp_options=DhcpOptions(
                dhcp_identifier=DhcpIdentifiers.MAC,
            ),
            dhcp_overrides=InterfaceConfigurationDhcpOverrides(
                ipv4=DhcpOverrides(
                    use_dns=True,
                    use_ntp=True,
                    use_mtu=True,
                    route_metric=100,
                ),
                ipv6=DhcpOverrides(
                    use_dns=True,
                    use_ntp=True,
                    use_mtu=True,
                    route_metric=100,
                ),
            ),
            link_local_ipv4=True,
            mtu=1500,
        )
        """
        _response = self._raw_client.update_interface_configuration(
            interface_name,
            disabled=disabled,
            dhcp4=dhcp4,
            dhcp6=dhcp6,
            ipv4address=ipv4address,
            ipv6address=ipv6address,
            gateway4=gateway4,
            gateway6=gateway6,
            managed=managed,
            dhcp_options=dhcp_options,
            dhcp_overrides=dhcp_overrides,
            link_local_ipv4=link_local_ipv4,
            mtu=mtu,
            request_options=request_options,
        )
        return _response.data


class AsyncInterfacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInterfacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInterfacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInterfacesClient
        """
        return self._raw_client

    async def list_interfaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> Interfaces:
        """
        Returns a list of all available interfaces

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interfaces
            Information about interfaces

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.list_interfaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_interfaces(request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Kinds, Modes

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.create_interface(
                name="lan01",
                hardware_address="AA:BB:CC:DD:EE:FF",
                link=True,
                disabled=True,
                kind=Kinds.ETHERNET,
                mode=Modes.WIRED,
                ip_forwarding=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_interface(
            name=name,
            hardware_address=hardware_address,
            link=link,
            disabled=disabled,
            kind=kind,
            mode=mode,
            ip_forwarding=ip_forwarding,
            arp_type=arp_type,
            request_options=request_options,
        )
        return _response.data

    async def get_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Interface:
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
        Interface
            Interface information and IPv4/IPv6 configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.get_interface(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface(interface_name, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Kinds, Modes

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.update_interface(
                interface_name="interfaceName",
                name="lan01",
                hardware_address="AA:BB:CC:DD:EE:FF",
                link=True,
                disabled=True,
                kind=Kinds.ETHERNET,
                mode=Modes.WIRED,
                ip_forwarding=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interface(
            interface_name,
            name=name,
            hardware_address=hardware_address,
            link=link,
            disabled=disabled,
            kind=kind,
            mode=mode,
            ip_forwarding=ip_forwarding,
            arp_type=arp_type,
            request_options=request_options,
        )
        return _response.data

    async def delete_interface(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.delete_interface(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_interface(interface_name, request_options=request_options)
        return _response.data

    async def get_interface_state(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> State:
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
        State
            Network state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.get_interface_state(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_state(interface_name, request_options=request_options)
        return _response.data

    async def list_interface_addresses(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IpAddresses:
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
        IpAddresses
            List of addresses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.list_interface_addresses(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_interface_addresses(interface_name, request_options=request_options)
        return _response.data

    async def get_interface_configuration(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InterfaceConfiguration:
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
        InterfaceConfiguration
            Configuration of the interface

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.get_interface_configuration(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_configuration(interface_name, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            DhcpIdentifiers,
            DhcpOptions,
            DhcpOverrides,
            InterfaceConfigurationDhcpOverrides,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interfaces.update_interface_configuration(
                interface_name="interfaceName",
                dhcp4=True,
                dhcp6=True,
                ipv4address=["192.168.1.1/16"],
                ipv6address=["fec0::dedc:abcd/64"],
                gateway4="192.168.1.254",
                gateway6="fec0::dedc:1",
                managed=False,
                dhcp_options=DhcpOptions(
                    dhcp_identifier=DhcpIdentifiers.MAC,
                ),
                dhcp_overrides=InterfaceConfigurationDhcpOverrides(
                    ipv4=DhcpOverrides(
                        use_dns=True,
                        use_ntp=True,
                        use_mtu=True,
                        route_metric=100,
                    ),
                    ipv6=DhcpOverrides(
                        use_dns=True,
                        use_ntp=True,
                        use_mtu=True,
                        route_metric=100,
                    ),
                ),
                link_local_ipv4=True,
                mtu=1500,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interface_configuration(
            interface_name,
            disabled=disabled,
            dhcp4=dhcp4,
            dhcp6=dhcp6,
            ipv4address=ipv4address,
            ipv6address=ipv6address,
            gateway4=gateway4,
            gateway6=gateway6,
            managed=managed,
            dhcp_options=dhcp_options,
            dhcp_overrides=dhcp_overrides,
            link_local_ipv4=link_local_ipv4,
            mtu=mtu,
            request_options=request_options,
        )
        return _response.data
