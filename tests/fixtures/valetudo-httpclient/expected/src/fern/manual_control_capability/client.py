

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawManualControlCapabilityClient, RawManualControlCapabilityClient
from .types.get_api_v2robot_capabilities_manual_control_capability_properties_response import (
    GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_manual_control_capability_response import (
    GetApiV2RobotCapabilitiesManualControlCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_manual_control_capability_request_action import (
    PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction,
)
from .types.put_api_v2robot_capabilities_manual_control_capability_request_movement_command import (
    PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand,
)


OMIT = typing.cast(typing.Any, ...)


class ManualControlCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManualControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManualControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManualControlCapabilityClient
        """
        return self._raw_client

    def get_manual_control_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesManualControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesManualControlCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.manual_control_capability.get_manual_control_status()
        """
        _response = self._raw_client.get_manual_control_status(request_options=request_options)
        return _response.data

    def control_robot(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction] = OMIT,
        movement_command: typing.Optional[
            PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        To perform manual control you must enable manual control mode by sending `action: "enable"` (and then
        `disable` when you're done).

        Once in manual control mode you can send movement commands.

        The amount of time taken to perform each movement and the exact movement types depend on the robot
        implementation.

        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction]

        movement_command : typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.manual_control_capability import (
            PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.manual_control_capability.control_robot(
            action=PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction.ENABLE,
        )
        """
        _response = self._raw_client.control_robot(
            action=action, movement_command=movement_command, request_options=request_options
        )
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.manual_control_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncManualControlCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManualControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManualControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManualControlCapabilityClient
        """
        return self._raw_client

    async def get_manual_control_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesManualControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesManualControlCapabilityResponse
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
            await client.manual_control_capability.get_manual_control_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_manual_control_status(request_options=request_options)
        return _response.data

    async def control_robot(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction] = OMIT,
        movement_command: typing.Optional[
            PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        To perform manual control you must enable manual control mode by sending `action: "enable"` (and then
        `disable` when you're done).

        Once in manual control mode you can send movement commands.

        The amount of time taken to perform each movement and the exact movement types depend on the robot
        implementation.

        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction]

        movement_command : typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.manual_control_capability import (
            PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.manual_control_capability.control_robot(
                action=PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction.ENABLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_robot(
            action=action, movement_command=movement_command, request_options=request_options
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse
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
            await client.manual_control_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
