

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ha_configurations import HaConfigurations
from ..types.ha_configurations_autocomplete import HaConfigurationsAutocomplete
from ..types.ha_configurations_group import HaConfigurationsGroup
from ..types.ha_configurations_interface import HaConfigurationsInterface
from .raw_client import AsyncRawHighAvailabilityConfigurationsClient, RawHighAvailabilityConfigurationsClient
from .types.autocomplete_ha_gateways_request_interface_type import AutocompleteHaGatewaysRequestInterfaceType
from .types.autocomplete_ha_netmasks_request_interface_type import AutocompleteHaNetmasksRequestInterfaceType
from .types.autocomplete_ha_ports_request_interface_type import AutocompleteHaPortsRequestInterfaceType
from .types.autocomplete_haip_addresses_request_interface_type import AutocompleteHaipAddressesRequestInterfaceType
from .types.delete_ha_configuration_response import DeleteHaConfigurationResponse


OMIT = typing.cast(typing.Any, ...)


class HighAvailabilityConfigurationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHighAvailabilityConfigurationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHighAvailabilityConfigurationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHighAvailabilityConfigurationsClient
        """
        return self._raw_client

    def get_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HaConfigurations:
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
        HaConfigurations
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.get_ha_configuration(
            device="device",
        )
        """
        _response = self._raw_client.get_ha_configuration(device=device, request_options=request_options)
        return _response.data

    def create_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurations:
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
        HaConfigurations
            Created

        Examples
        --------
        from fern import (
            FernApi,
            HaConfigurationsGroup,
            HaConfigurationsGroupElectionOption,
            HaConfigurationsGroupElectionOptionHaRole,
            HaConfigurationsGroupMode,
            HaConfigurationsInterface,
            HaConfigurationsInterfaceHa1,
            HaConfigurationsInterfaceHa2,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.create_ha_configuration(
            interface=HaConfigurationsInterface(
                ha1=HaConfigurationsInterfaceHa1(
                    port="management",
                ),
                ha2=HaConfigurationsInterfaceHa2(
                    port="port",
                    ip_address="ip_address",
                    netmask="netmask",
                ),
            ),
            group=HaConfigurationsGroup(
                group_id="1",
                election_option=HaConfigurationsGroupElectionOption(
                    ha_role=HaConfigurationsGroupElectionOptionHaRole.PRIMARY,
                ),
                peer_ip="peer_ip",
                peer_serial="peer_serial",
                mode=HaConfigurationsGroupMode(),
            ),
        )
        """
        _response = self._raw_client.create_ha_configuration(
            interface=interface,
            group=group,
            device=device,
            enabled=enabled,
            location=location,
            request_options=request_options,
        )
        return _response.data

    def update_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurations:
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
        HaConfigurations
            OK

        Examples
        --------
        from fern import (
            FernApi,
            HaConfigurationsGroup,
            HaConfigurationsGroupElectionOption,
            HaConfigurationsGroupElectionOptionHaRole,
            HaConfigurationsGroupMode,
            HaConfigurationsInterface,
            HaConfigurationsInterfaceHa1,
            HaConfigurationsInterfaceHa2,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.update_ha_configuration(
            interface=HaConfigurationsInterface(
                ha1=HaConfigurationsInterfaceHa1(
                    port="management",
                ),
                ha2=HaConfigurationsInterfaceHa2(
                    port="port",
                    ip_address="ip_address",
                    netmask="netmask",
                ),
            ),
            group=HaConfigurationsGroup(
                group_id="1",
                election_option=HaConfigurationsGroupElectionOption(
                    ha_role=HaConfigurationsGroupElectionOptionHaRole.PRIMARY,
                ),
                peer_ip="peer_ip",
                peer_serial="peer_serial",
                mode=HaConfigurationsGroupMode(),
            ),
        )
        """
        _response = self._raw_client.update_ha_configuration(
            interface=interface,
            group=group,
            device=device,
            enabled=enabled,
            location=location,
            request_options=request_options,
        )
        return _response.data

    def delete_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteHaConfigurationResponse:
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
        DeleteHaConfigurationResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.delete_ha_configuration(
            device="device",
        )
        """
        _response = self._raw_client.delete_ha_configuration(device=device, request_options=request_options)
        return _response.data

    def autocomplete_ha_ports(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaPortsRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        from fern.high_availability_configurations import (
            AutocompleteHaPortsRequestInterfaceType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.autocomplete_ha_ports(
            device_id="device_id",
            interface_type=AutocompleteHaPortsRequestInterfaceType.HA1,
        )
        """
        _response = self._raw_client.autocomplete_ha_ports(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def autocomplete_haip_addresses(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaipAddressesRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        from fern.high_availability_configurations import (
            AutocompleteHaipAddressesRequestInterfaceType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.autocomplete_haip_addresses(
            device_id="device_id",
            interface_type=AutocompleteHaipAddressesRequestInterfaceType.HA1,
        )
        """
        _response = self._raw_client.autocomplete_haip_addresses(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def autocomplete_ha_netmasks(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaNetmasksRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        from fern.high_availability_configurations import (
            AutocompleteHaNetmasksRequestInterfaceType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.autocomplete_ha_netmasks(
            device_id="device_id",
            interface_type=AutocompleteHaNetmasksRequestInterfaceType.HA1,
        )
        """
        _response = self._raw_client.autocomplete_ha_netmasks(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def autocomplete_ha_gateways(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaGatewaysRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        from fern.high_availability_configurations import (
            AutocompleteHaGatewaysRequestInterfaceType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_configurations.autocomplete_ha_gateways(
            device_id="device_id",
            interface_type=AutocompleteHaGatewaysRequestInterfaceType.HA1,
        )
        """
        _response = self._raw_client.autocomplete_ha_gateways(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data


class AsyncHighAvailabilityConfigurationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHighAvailabilityConfigurationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHighAvailabilityConfigurationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHighAvailabilityConfigurationsClient
        """
        return self._raw_client

    async def get_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HaConfigurations:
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
        HaConfigurations
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.get_ha_configuration(
                device="device",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ha_configuration(device=device, request_options=request_options)
        return _response.data

    async def create_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurations:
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
        HaConfigurations
            Created

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            HaConfigurationsGroup,
            HaConfigurationsGroupElectionOption,
            HaConfigurationsGroupElectionOptionHaRole,
            HaConfigurationsGroupMode,
            HaConfigurationsInterface,
            HaConfigurationsInterfaceHa1,
            HaConfigurationsInterfaceHa2,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.create_ha_configuration(
                interface=HaConfigurationsInterface(
                    ha1=HaConfigurationsInterfaceHa1(
                        port="management",
                    ),
                    ha2=HaConfigurationsInterfaceHa2(
                        port="port",
                        ip_address="ip_address",
                        netmask="netmask",
                    ),
                ),
                group=HaConfigurationsGroup(
                    group_id="1",
                    election_option=HaConfigurationsGroupElectionOption(
                        ha_role=HaConfigurationsGroupElectionOptionHaRole.PRIMARY,
                    ),
                    peer_ip="peer_ip",
                    peer_serial="peer_serial",
                    mode=HaConfigurationsGroupMode(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_ha_configuration(
            interface=interface,
            group=group,
            device=device,
            enabled=enabled,
            location=location,
            request_options=request_options,
        )
        return _response.data

    async def update_ha_configuration(
        self,
        *,
        interface: HaConfigurationsInterface,
        group: HaConfigurationsGroup,
        device: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurations:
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
        HaConfigurations
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            HaConfigurationsGroup,
            HaConfigurationsGroupElectionOption,
            HaConfigurationsGroupElectionOptionHaRole,
            HaConfigurationsGroupMode,
            HaConfigurationsInterface,
            HaConfigurationsInterfaceHa1,
            HaConfigurationsInterfaceHa2,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.update_ha_configuration(
                interface=HaConfigurationsInterface(
                    ha1=HaConfigurationsInterfaceHa1(
                        port="management",
                    ),
                    ha2=HaConfigurationsInterfaceHa2(
                        port="port",
                        ip_address="ip_address",
                        netmask="netmask",
                    ),
                ),
                group=HaConfigurationsGroup(
                    group_id="1",
                    election_option=HaConfigurationsGroupElectionOption(
                        ha_role=HaConfigurationsGroupElectionOptionHaRole.PRIMARY,
                    ),
                    peer_ip="peer_ip",
                    peer_serial="peer_serial",
                    mode=HaConfigurationsGroupMode(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_ha_configuration(
            interface=interface,
            group=group,
            device=device,
            enabled=enabled,
            location=location,
            request_options=request_options,
        )
        return _response.data

    async def delete_ha_configuration(
        self, *, device: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteHaConfigurationResponse:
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
        DeleteHaConfigurationResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.delete_ha_configuration(
                device="device",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_ha_configuration(device=device, request_options=request_options)
        return _response.data

    async def autocomplete_ha_ports(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaPortsRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        import asyncio

        from fern.high_availability_configurations import (
            AutocompleteHaPortsRequestInterfaceType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.autocomplete_ha_ports(
                device_id="device_id",
                interface_type=AutocompleteHaPortsRequestInterfaceType.HA1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.autocomplete_ha_ports(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def autocomplete_haip_addresses(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaipAddressesRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        import asyncio

        from fern.high_availability_configurations import (
            AutocompleteHaipAddressesRequestInterfaceType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.autocomplete_haip_addresses(
                device_id="device_id",
                interface_type=AutocompleteHaipAddressesRequestInterfaceType.HA1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.autocomplete_haip_addresses(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def autocomplete_ha_netmasks(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaNetmasksRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        import asyncio

        from fern.high_availability_configurations import (
            AutocompleteHaNetmasksRequestInterfaceType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.autocomplete_ha_netmasks(
                device_id="device_id",
                interface_type=AutocompleteHaNetmasksRequestInterfaceType.HA1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.autocomplete_ha_netmasks(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def autocomplete_ha_gateways(
        self,
        *,
        device_id: str,
        interface_type: AutocompleteHaGatewaysRequestInterfaceType,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HaConfigurationsAutocomplete:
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
        HaConfigurationsAutocomplete
            OK

        Examples
        --------
        import asyncio

        from fern.high_availability_configurations import (
            AutocompleteHaGatewaysRequestInterfaceType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_configurations.autocomplete_ha_gateways(
                device_id="device_id",
                interface_type=AutocompleteHaGatewaysRequestInterfaceType.HA1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.autocomplete_ha_gateways(
            device_id=device_id,
            interface_type=interface_type,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data
