

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.access_point import AccessPoint
from ..types.one_of_configurations import OneOfConfigurations
from ..types.security_config import SecurityConfig
from ..types.security_protocols import SecurityProtocols
from ..types.ssi_ds import SsiDs
from ..types.ssid import Ssid
from .raw_client import AsyncRawSecurityClient, RawSecurityClient


OMIT = typing.cast(typing.Any, ...)


class SecurityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSecurityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSecurityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSecurityClient
        """
        return self._raw_client

    def get_wired_security_config(
        self, wired_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityConfig:
        """
        Returns security configuration of wired network interface

        Parameters
        ----------
        wired_interface_name : str
            Name of wired interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityConfig
            Operation successful.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_wired_security_config(
            wired_interface_name="eth0",
        )
        """
        _response = self._raw_client.get_wired_security_config(wired_interface_name, request_options=request_options)
        return _response.data

    def update_wired_security_config(
        self,
        wired_interface_name: str,
        *,
        enabled: bool,
        protocol: str,
        auth_method: str,
        configuration: OneOfConfigurations,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates security configuration of wired network interface

        Parameters
        ----------
        wired_interface_name : str
            Name of wired interface

        enabled : bool
            if true, security configuration is enabled.

        protocol : str
            security protocol

        auth_method : str
            authentication method

        configuration : OneOfConfigurations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AuthMethodConfigurationTypes, EappeapConfig, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.update_wired_security_config(
            wired_interface_name="eth0",
            enabled=True,
            protocol="ieee8021x",
            auth_method="eap-tls",
            configuration=EappeapConfig(
                config_type=AuthMethodConfigurationTypes.EAPTLS,
                identity="client",
                ca="ca.crt",
                cert="client.crt",
                private_key="client.key",
                private_key_password="password",
                password="password",
            ),
        )
        """
        _response = self._raw_client.update_wired_security_config(
            wired_interface_name,
            enabled=enabled,
            protocol=protocol,
            auth_method=auth_method,
            configuration=configuration,
            request_options=request_options,
        )
        return _response.data

    def get_interface_access_point(
        self, wireless_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccessPoint:
        """
        Returns accesspoint configuration of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessPoint
            Operation successful.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_interface_access_point(
            wireless_interface_name="wlan0",
        )
        """
        _response = self._raw_client.get_interface_access_point(
            wireless_interface_name, request_options=request_options
        )
        return _response.data

    def update_interface_access_point(
        self,
        wireless_interface_name: str,
        *,
        ssid: str,
        security: typing.Optional[SecurityConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates wireless access point of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            ssid provided by accesspoint

        security : typing.Optional[SecurityConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AuthMethodConfigurationTypes,
            EappeapConfig,
            FernApi,
            SecurityConfig,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.update_interface_access_point(
            wireless_interface_name="wlan0",
            ssid="ctrlX-AP",
            security=SecurityConfig(
                enabled=True,
                protocol="ieee8021x",
                auth_method="eap-tls",
                configuration=EappeapConfig(
                    config_type=AuthMethodConfigurationTypes.EAPTLS,
                    identity="client",
                    ca="ca.crt",
                    cert="client.crt",
                    private_key="client.key",
                    private_key_password="password",
                    password="password",
                ),
            ),
        )
        """
        _response = self._raw_client.update_interface_access_point(
            wireless_interface_name, ssid=ssid, security=security, request_options=request_options
        )
        return _response.data

    def get_interface_access_point_security(
        self, wireless_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityConfig:
        """
        Returns accesspoint security configuration of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityConfig
            Operation successful.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_interface_access_point_security(
            wireless_interface_name="wlan0",
        )
        """
        _response = self._raw_client.get_interface_access_point_security(
            wireless_interface_name, request_options=request_options
        )
        return _response.data

    def update_interface_access_point_security(
        self,
        wireless_interface_name: str,
        *,
        enabled: bool,
        protocol: str,
        auth_method: str,
        configuration: OneOfConfigurations,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates accesspoint security configuration of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        enabled : bool
            if true, security configuration is enabled.

        protocol : str
            security protocol

        auth_method : str
            authentication method

        configuration : OneOfConfigurations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AuthMethodConfigurationTypes, EappeapConfig, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.update_interface_access_point_security(
            wireless_interface_name="wlan0",
            enabled=True,
            protocol="ieee8021x",
            auth_method="eap-tls",
            configuration=EappeapConfig(
                config_type=AuthMethodConfigurationTypes.EAPTLS,
                identity="client",
                ca="ca.crt",
                cert="client.crt",
                private_key="client.key",
                private_key_password="password",
                password="password",
            ),
        )
        """
        _response = self._raw_client.update_interface_access_point_security(
            wireless_interface_name,
            enabled=enabled,
            protocol=protocol,
            auth_method=auth_method,
            configuration=configuration,
            request_options=request_options,
        )
        return _response.data

    def get_interface_ssi_ds(
        self, wireless_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SsiDs:
        """
        Get the ssids of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SsiDs
            List of ssids of interface

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_interface_ssi_ds(
            wireless_interface_name="wlan0",
        )
        """
        _response = self._raw_client.get_interface_ssi_ds(wireless_interface_name, request_options=request_options)
        return _response.data

    def create_interface_ssid(
        self,
        wireless_interface_name: str,
        *,
        ssid: str,
        autoconnect: typing.Optional[bool] = OMIT,
        connected: typing.Optional[bool] = OMIT,
        state: typing.Optional[str] = OMIT,
        security: typing.Optional[SecurityConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add ssid for the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            The ssid of the wireless network

        autoconnect : typing.Optional[bool]
            if true, autoconnect for this ssid is enabled

        connected : typing.Optional[bool]
            show connected ssid

        state : typing.Optional[str]
            Show the current state for the ssid, e.g. wrong password, general problem, ...

        security : typing.Optional[SecurityConfig]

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
        client.security.create_interface_ssid(
            wireless_interface_name="wlan0",
            ssid="wlan-xyz",
        )
        """
        _response = self._raw_client.create_interface_ssid(
            wireless_interface_name,
            ssid=ssid,
            autoconnect=autoconnect,
            connected=connected,
            state=state,
            security=security,
            request_options=request_options,
        )
        return _response.data

    def get_interface_ssid(
        self, wireless_interface_name: str, ssid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Ssid:
        """
        Get the ssid of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ssid
            Ssid information of interface

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_interface_ssid(
            wireless_interface_name="wlan0",
            ssid="mySSID",
        )
        """
        _response = self._raw_client.get_interface_ssid(wireless_interface_name, ssid, request_options=request_options)
        return _response.data

    def update_interface_ssid(
        self,
        wireless_interface_name: str,
        ssid: str,
        *,
        autoconnect: typing.Optional[bool] = OMIT,
        connected: typing.Optional[bool] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update settings for ssid from the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        autoconnect : typing.Optional[bool]
            if true, autoconnect for this ssid is enabled

        connected : typing.Optional[bool]
            show connected ssid

        state : typing.Optional[str]
            Show the current state for the ssid, e.g. wrong password, general problem, ...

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
        client.security.update_interface_ssid(
            wireless_interface_name="wlan0",
            ssid="mySSID",
            autoconnect=True,
            connected=True,
            state="wifi password wrong",
        )
        """
        _response = self._raw_client.update_interface_ssid(
            wireless_interface_name,
            ssid,
            autoconnect=autoconnect,
            connected=connected,
            state=state,
            request_options=request_options,
        )
        return _response.data

    def remove_interface_ssid(
        self, wireless_interface_name: str, ssid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove ssid from the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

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
        client.security.remove_interface_ssid(
            wireless_interface_name="wlan0",
            ssid="mySSID",
        )
        """
        _response = self._raw_client.remove_interface_ssid(
            wireless_interface_name, ssid, request_options=request_options
        )
        return _response.data

    def get_interface_ssid_security(
        self, wireless_interface_name: str, ssid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityConfig:
        """
        Get the ssid security settings of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityConfig
            Security settings for ssid of interface

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_interface_ssid_security(
            wireless_interface_name="wlan0",
            ssid="mySSID",
        )
        """
        _response = self._raw_client.get_interface_ssid_security(
            wireless_interface_name, ssid, request_options=request_options
        )
        return _response.data

    def update_interface_ssid_security(
        self,
        wireless_interface_name: str,
        ssid: str,
        *,
        enabled: bool,
        protocol: str,
        auth_method: str,
        configuration: OneOfConfigurations,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the ssid security settings of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        enabled : bool
            if true, security configuration is enabled.

        protocol : str
            security protocol

        auth_method : str
            authentication method

        configuration : OneOfConfigurations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AuthMethodConfigurationTypes, EappeapConfig, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.update_interface_ssid_security(
            wireless_interface_name="wlan0",
            ssid="mySSID",
            enabled=True,
            protocol="ieee8021x",
            auth_method="eap-tls",
            configuration=EappeapConfig(
                config_type=AuthMethodConfigurationTypes.EAPTLS,
                identity="client",
                ca="ca.crt",
                cert="client.crt",
                private_key="client.key",
                private_key_password="password",
                password="password",
            ),
        )
        """
        _response = self._raw_client.update_interface_ssid_security(
            wireless_interface_name,
            ssid,
            enabled=enabled,
            protocol=protocol,
            auth_method=auth_method,
            configuration=configuration,
            request_options=request_options,
        )
        return _response.data

    def get_supported_security_protocols(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityProtocols:
        """
        Returns details of all supported security protocols

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityProtocols
            Operation successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.security.get_supported_security_protocols(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.get_supported_security_protocols(interface_name, request_options=request_options)
        return _response.data


class AsyncSecurityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSecurityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSecurityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSecurityClient
        """
        return self._raw_client

    async def get_wired_security_config(
        self, wired_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityConfig:
        """
        Returns security configuration of wired network interface

        Parameters
        ----------
        wired_interface_name : str
            Name of wired interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityConfig
            Operation successful.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_wired_security_config(
                wired_interface_name="eth0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_wired_security_config(
            wired_interface_name, request_options=request_options
        )
        return _response.data

    async def update_wired_security_config(
        self,
        wired_interface_name: str,
        *,
        enabled: bool,
        protocol: str,
        auth_method: str,
        configuration: OneOfConfigurations,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates security configuration of wired network interface

        Parameters
        ----------
        wired_interface_name : str
            Name of wired interface

        enabled : bool
            if true, security configuration is enabled.

        protocol : str
            security protocol

        auth_method : str
            authentication method

        configuration : OneOfConfigurations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthMethodConfigurationTypes, EappeapConfig

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.update_wired_security_config(
                wired_interface_name="eth0",
                enabled=True,
                protocol="ieee8021x",
                auth_method="eap-tls",
                configuration=EappeapConfig(
                    config_type=AuthMethodConfigurationTypes.EAPTLS,
                    identity="client",
                    ca="ca.crt",
                    cert="client.crt",
                    private_key="client.key",
                    private_key_password="password",
                    password="password",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_wired_security_config(
            wired_interface_name,
            enabled=enabled,
            protocol=protocol,
            auth_method=auth_method,
            configuration=configuration,
            request_options=request_options,
        )
        return _response.data

    async def get_interface_access_point(
        self, wireless_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccessPoint:
        """
        Returns accesspoint configuration of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessPoint
            Operation successful.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_interface_access_point(
                wireless_interface_name="wlan0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_access_point(
            wireless_interface_name, request_options=request_options
        )
        return _response.data

    async def update_interface_access_point(
        self,
        wireless_interface_name: str,
        *,
        ssid: str,
        security: typing.Optional[SecurityConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates wireless access point of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            ssid provided by accesspoint

        security : typing.Optional[SecurityConfig]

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
            AuthMethodConfigurationTypes,
            EappeapConfig,
            SecurityConfig,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.update_interface_access_point(
                wireless_interface_name="wlan0",
                ssid="ctrlX-AP",
                security=SecurityConfig(
                    enabled=True,
                    protocol="ieee8021x",
                    auth_method="eap-tls",
                    configuration=EappeapConfig(
                        config_type=AuthMethodConfigurationTypes.EAPTLS,
                        identity="client",
                        ca="ca.crt",
                        cert="client.crt",
                        private_key="client.key",
                        private_key_password="password",
                        password="password",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interface_access_point(
            wireless_interface_name, ssid=ssid, security=security, request_options=request_options
        )
        return _response.data

    async def get_interface_access_point_security(
        self, wireless_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityConfig:
        """
        Returns accesspoint security configuration of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityConfig
            Operation successful.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_interface_access_point_security(
                wireless_interface_name="wlan0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_access_point_security(
            wireless_interface_name, request_options=request_options
        )
        return _response.data

    async def update_interface_access_point_security(
        self,
        wireless_interface_name: str,
        *,
        enabled: bool,
        protocol: str,
        auth_method: str,
        configuration: OneOfConfigurations,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates accesspoint security configuration of wireless network interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        enabled : bool
            if true, security configuration is enabled.

        protocol : str
            security protocol

        auth_method : str
            authentication method

        configuration : OneOfConfigurations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthMethodConfigurationTypes, EappeapConfig

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.update_interface_access_point_security(
                wireless_interface_name="wlan0",
                enabled=True,
                protocol="ieee8021x",
                auth_method="eap-tls",
                configuration=EappeapConfig(
                    config_type=AuthMethodConfigurationTypes.EAPTLS,
                    identity="client",
                    ca="ca.crt",
                    cert="client.crt",
                    private_key="client.key",
                    private_key_password="password",
                    password="password",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interface_access_point_security(
            wireless_interface_name,
            enabled=enabled,
            protocol=protocol,
            auth_method=auth_method,
            configuration=configuration,
            request_options=request_options,
        )
        return _response.data

    async def get_interface_ssi_ds(
        self, wireless_interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SsiDs:
        """
        Get the ssids of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SsiDs
            List of ssids of interface

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_interface_ssi_ds(
                wireless_interface_name="wlan0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_ssi_ds(
            wireless_interface_name, request_options=request_options
        )
        return _response.data

    async def create_interface_ssid(
        self,
        wireless_interface_name: str,
        *,
        ssid: str,
        autoconnect: typing.Optional[bool] = OMIT,
        connected: typing.Optional[bool] = OMIT,
        state: typing.Optional[str] = OMIT,
        security: typing.Optional[SecurityConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add ssid for the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            The ssid of the wireless network

        autoconnect : typing.Optional[bool]
            if true, autoconnect for this ssid is enabled

        connected : typing.Optional[bool]
            show connected ssid

        state : typing.Optional[str]
            Show the current state for the ssid, e.g. wrong password, general problem, ...

        security : typing.Optional[SecurityConfig]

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
            await client.security.create_interface_ssid(
                wireless_interface_name="wlan0",
                ssid="wlan-xyz",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_interface_ssid(
            wireless_interface_name,
            ssid=ssid,
            autoconnect=autoconnect,
            connected=connected,
            state=state,
            security=security,
            request_options=request_options,
        )
        return _response.data

    async def get_interface_ssid(
        self, wireless_interface_name: str, ssid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Ssid:
        """
        Get the ssid of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ssid
            Ssid information of interface

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_interface_ssid(
                wireless_interface_name="wlan0",
                ssid="mySSID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_ssid(
            wireless_interface_name, ssid, request_options=request_options
        )
        return _response.data

    async def update_interface_ssid(
        self,
        wireless_interface_name: str,
        ssid: str,
        *,
        autoconnect: typing.Optional[bool] = OMIT,
        connected: typing.Optional[bool] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update settings for ssid from the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        autoconnect : typing.Optional[bool]
            if true, autoconnect for this ssid is enabled

        connected : typing.Optional[bool]
            show connected ssid

        state : typing.Optional[str]
            Show the current state for the ssid, e.g. wrong password, general problem, ...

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
            await client.security.update_interface_ssid(
                wireless_interface_name="wlan0",
                ssid="mySSID",
                autoconnect=True,
                connected=True,
                state="wifi password wrong",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interface_ssid(
            wireless_interface_name,
            ssid,
            autoconnect=autoconnect,
            connected=connected,
            state=state,
            request_options=request_options,
        )
        return _response.data

    async def remove_interface_ssid(
        self, wireless_interface_name: str, ssid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove ssid from the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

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
            await client.security.remove_interface_ssid(
                wireless_interface_name="wlan0",
                ssid="mySSID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_interface_ssid(
            wireless_interface_name, ssid, request_options=request_options
        )
        return _response.data

    async def get_interface_ssid_security(
        self, wireless_interface_name: str, ssid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityConfig:
        """
        Get the ssid security settings of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityConfig
            Security settings for ssid of interface

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_interface_ssid_security(
                wireless_interface_name="wlan0",
                ssid="mySSID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interface_ssid_security(
            wireless_interface_name, ssid, request_options=request_options
        )
        return _response.data

    async def update_interface_ssid_security(
        self,
        wireless_interface_name: str,
        ssid: str,
        *,
        enabled: bool,
        protocol: str,
        auth_method: str,
        configuration: OneOfConfigurations,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the ssid security settings of the interface

        Parameters
        ----------
        wireless_interface_name : str
            Name of wireless interface

        ssid : str
            SSID of interface

        enabled : bool
            if true, security configuration is enabled.

        protocol : str
            security protocol

        auth_method : str
            authentication method

        configuration : OneOfConfigurations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthMethodConfigurationTypes, EappeapConfig

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.update_interface_ssid_security(
                wireless_interface_name="wlan0",
                ssid="mySSID",
                enabled=True,
                protocol="ieee8021x",
                auth_method="eap-tls",
                configuration=EappeapConfig(
                    config_type=AuthMethodConfigurationTypes.EAPTLS,
                    identity="client",
                    ca="ca.crt",
                    cert="client.crt",
                    private_key="client.key",
                    private_key_password="password",
                    password="password",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interface_ssid_security(
            wireless_interface_name,
            ssid,
            enabled=enabled,
            protocol=protocol,
            auth_method=auth_method,
            configuration=configuration,
            request_options=request_options,
        )
        return _response.data

    async def get_supported_security_protocols(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SecurityProtocols:
        """
        Returns details of all supported security protocols

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecurityProtocols
            Operation successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.security.get_supported_security_protocols(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_supported_security_protocols(
            interface_name, request_options=request_options
        )
        return _response.data
