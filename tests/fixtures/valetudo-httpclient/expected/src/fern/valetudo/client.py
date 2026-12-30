

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawValetudoClient, RawValetudoClient
from .types.get_api_v2valetudo_config_customizations_response import GetApiV2ValetudoConfigCustomizationsResponse
from .types.get_api_v2valetudo_config_interfaces_http_auth_basic_response import (
    GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse,
)
from .types.get_api_v2valetudo_config_interfaces_mqtt_response import GetApiV2ValetudoConfigInterfacesMqttResponse
from .types.get_api_v2valetudo_log_level_response import GetApiV2ValetudoLogLevelResponse
from .types.get_api_v2valetudo_response import GetApiV2ValetudoResponse
from .types.get_api_v2valetudo_version_response import GetApiV2ValetudoVersionResponse
from .types.put_api_v2valetudo_action_request_action import PutApiV2ValetudoActionRequestAction
from .types.put_api_v2valetudo_config_interfaces_mqtt_request_connection import (
    PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
)
from .types.put_api_v2valetudo_config_interfaces_mqtt_request_customizations import (
    PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
)
from .types.put_api_v2valetudo_config_interfaces_mqtt_request_identity import (
    PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
)
from .types.put_api_v2valetudo_config_interfaces_mqtt_request_interfaces import (
    PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
)
from .types.put_api_v2valetudo_config_interfaces_mqtt_request_optional_exposed_capabilities_item import (
    PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem,
)
from .types.put_api_v2valetudo_log_level_request_level import PutApiV2ValetudoLogLevelRequestLevel


OMIT = typing.cast(typing.Any, ...)


class ValetudoClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawValetudoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawValetudoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawValetudoClient
        """
        return self._raw_client

    def get_basic_valetudo_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_basic_valetudo_info()
        """
        _response = self._raw_client.get_basic_valetudo_info(request_options=request_options)
        return _response.data

    def interact_with_valetudo(
        self,
        *,
        action: typing.Optional[PutApiV2ValetudoActionRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2ValetudoActionRequestAction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern.valetudo import PutApiV2ValetudoActionRequestAction

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.interact_with_valetudo(
            action=PutApiV2ValetudoActionRequestAction.DISMISS_WELCOME_DIALOG,
        )
        """
        _response = self._raw_client.interact_with_valetudo(action=action, request_options=request_options)
        return _response.data

    def get_valetudo_version(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoVersionResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoVersionResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_valetudo_version()
        """
        _response = self._raw_client.get_valetudo_version(request_options=request_options)
        return _response.data

    def get_full_log(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_full_log()
        """
        _response = self._raw_client.get_full_log(request_options=request_options)
        return _response.data

    def get_new_log_lines_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.Dict[str, typing.Any]]:
        """
        Retrieve new log lines.

        Note! This endpoint provides SSE events. Swagger does not support it.
        Note! This endpoint provides raw text, do not try to decode it as JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.Dict[str, typing.Any]]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.valetudo.get_new_log_lines_sse_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.get_new_log_lines_sse_events(request_options=request_options) as r:
            yield from r.data

    def get_log_level(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoLogLevelResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoLogLevelResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_log_level()
        """
        _response = self._raw_client.get_log_level(request_options=request_options)
        return _response.data

    def set_log_level(
        self,
        *,
        level: typing.Optional[PutApiV2ValetudoLogLevelRequestLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Log level retrieved from GET presets

        Parameters
        ----------
        level : typing.Optional[PutApiV2ValetudoLogLevelRequestLevel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.set_log_level()
        """
        _response = self._raw_client.set_log_level(level=level, request_options=request_options)
        return _response.data

    def get_mqtt_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoConfigInterfacesMqttResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoConfigInterfacesMqttResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_mqtt_configuration()
        """
        _response = self._raw_client.get_mqtt_configuration(request_options=request_options)
        return _response.data

    def update_mqtt_configuration(
        self,
        *,
        enabled: bool,
        connection: PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
        identity: PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
        customizations: PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
        interfaces: PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
        optional_exposed_capabilities: typing.Optional[
            typing.Sequence[PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        connection : PutApiV2ValetudoConfigInterfacesMqttRequestConnection

        identity : PutApiV2ValetudoConfigInterfacesMqttRequestIdentity

        customizations : PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations

        interfaces : PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces

        optional_exposed_capabilities : typing.Optional[typing.Sequence[PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.valetudo import (
            PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
            PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
            PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
            PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
            PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant,
            PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.update_mqtt_configuration(
            enabled=True,
            connection=PutApiV2ValetudoConfigInterfacesMqttRequestConnection(
                host="host",
                port=1,
            ),
            identity=PutApiV2ValetudoConfigInterfacesMqttRequestIdentity(),
            customizations=PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations(),
            interfaces=PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces(
                homie=PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie(
                    enabled=True,
                    add_icbinv_map_property=True,
                    clean_attributes_on_shutdown=True,
                ),
                homeassistant=PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant(
                    enabled=True,
                    clean_autoconf_on_shutdown=True,
                ),
            ),
        )
        """
        _response = self._raw_client.update_mqtt_configuration(
            enabled=enabled,
            connection=connection,
            identity=identity,
            customizations=customizations,
            interfaces=interfaces,
            optional_exposed_capabilities=optional_exposed_capabilities,
            request_options=request_options,
        )
        return _response.data

    def get_http_basic_auth_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_http_basic_auth_configuration()
        """
        _response = self._raw_client.get_http_basic_auth_configuration(request_options=request_options)
        return _response.data

    def update_http_basic_auth_configuration(
        self, *, enabled: bool, username: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.update_http_basic_auth_configuration(
            enabled=True,
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.update_http_basic_auth_configuration(
            enabled=enabled, username=username, password=password, request_options=request_options
        )
        return _response.data

    def get_valetudo_customizations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoConfigCustomizationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoConfigCustomizationsResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.get_valetudo_customizations()
        """
        _response = self._raw_client.get_valetudo_customizations(request_options=request_options)
        return _response.data

    def update_valetudo_customizations(
        self, *, friendly_name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        friendly_name : typing.Optional[str]
            An optional user-defined friendly name for the Valetudo instance

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.update_valetudo_customizations()
        """
        _response = self._raw_client.update_valetudo_customizations(
            friendly_name=friendly_name, request_options=request_options
        )
        return _response.data

    def list_available_api_endpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo.list_available_api_endpoints()
        """
        _response = self._raw_client.list_available_api_endpoints(request_options=request_options)
        return _response.data


class AsyncValetudoClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawValetudoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawValetudoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawValetudoClient
        """
        return self._raw_client

    async def get_basic_valetudo_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_basic_valetudo_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_basic_valetudo_info(request_options=request_options)
        return _response.data

    async def interact_with_valetudo(
        self,
        *,
        action: typing.Optional[PutApiV2ValetudoActionRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2ValetudoActionRequestAction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        import asyncio

        from fern.valetudo import PutApiV2ValetudoActionRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.interact_with_valetudo(
                action=PutApiV2ValetudoActionRequestAction.DISMISS_WELCOME_DIALOG,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.interact_with_valetudo(action=action, request_options=request_options)
        return _response.data

    async def get_valetudo_version(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoVersionResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoVersionResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_valetudo_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_valetudo_version(request_options=request_options)
        return _response.data

    async def get_full_log(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_full_log()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_full_log(request_options=request_options)
        return _response.data

    async def get_new_log_lines_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.Dict[str, typing.Any]]:
        """
        Retrieve new log lines.

        Note! This endpoint provides SSE events. Swagger does not support it.
        Note! This endpoint provides raw text, do not try to decode it as JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.Dict[str, typing.Any]]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.valetudo.get_new_log_lines_sse_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.get_new_log_lines_sse_events(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_log_level(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoLogLevelResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoLogLevelResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_log_level()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_level(request_options=request_options)
        return _response.data

    async def set_log_level(
        self,
        *,
        level: typing.Optional[PutApiV2ValetudoLogLevelRequestLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Log level retrieved from GET presets

        Parameters
        ----------
        level : typing.Optional[PutApiV2ValetudoLogLevelRequestLevel]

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.set_log_level()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_log_level(level=level, request_options=request_options)
        return _response.data

    async def get_mqtt_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoConfigInterfacesMqttResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoConfigInterfacesMqttResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_mqtt_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mqtt_configuration(request_options=request_options)
        return _response.data

    async def update_mqtt_configuration(
        self,
        *,
        enabled: bool,
        connection: PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
        identity: PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
        customizations: PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
        interfaces: PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
        optional_exposed_capabilities: typing.Optional[
            typing.Sequence[PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        connection : PutApiV2ValetudoConfigInterfacesMqttRequestConnection

        identity : PutApiV2ValetudoConfigInterfacesMqttRequestIdentity

        customizations : PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations

        interfaces : PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces

        optional_exposed_capabilities : typing.Optional[typing.Sequence[PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.valetudo import (
            PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
            PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
            PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
            PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
            PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant,
            PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.update_mqtt_configuration(
                enabled=True,
                connection=PutApiV2ValetudoConfigInterfacesMqttRequestConnection(
                    host="host",
                    port=1,
                ),
                identity=PutApiV2ValetudoConfigInterfacesMqttRequestIdentity(),
                customizations=PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations(),
                interfaces=PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces(
                    homie=PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie(
                        enabled=True,
                        add_icbinv_map_property=True,
                        clean_attributes_on_shutdown=True,
                    ),
                    homeassistant=PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant(
                        enabled=True,
                        clean_autoconf_on_shutdown=True,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_mqtt_configuration(
            enabled=enabled,
            connection=connection,
            identity=identity,
            customizations=customizations,
            interfaces=interfaces,
            optional_exposed_capabilities=optional_exposed_capabilities,
            request_options=request_options,
        )
        return _response.data

    async def get_http_basic_auth_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_http_basic_auth_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_http_basic_auth_configuration(request_options=request_options)
        return _response.data

    async def update_http_basic_auth_configuration(
        self, *, enabled: bool, username: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        username : str

        password : str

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.update_http_basic_auth_configuration(
                enabled=True,
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_http_basic_auth_configuration(
            enabled=enabled, username=username, password=password, request_options=request_options
        )
        return _response.data

    async def get_valetudo_customizations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2ValetudoConfigCustomizationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2ValetudoConfigCustomizationsResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.get_valetudo_customizations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_valetudo_customizations(request_options=request_options)
        return _response.data

    async def update_valetudo_customizations(
        self, *, friendly_name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        friendly_name : typing.Optional[str]
            An optional user-defined friendly name for the Valetudo instance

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.update_valetudo_customizations()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_valetudo_customizations(
            friendly_name=friendly_name, request_options=request_options
        )
        return _response.data

    async def list_available_api_endpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo.list_available_api_endpoints()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_available_api_endpoints(request_options=request_options)
        return _response.data
