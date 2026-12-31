

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawBasicControlCapabilityClient, RawBasicControlCapabilityClient
from .types.put_api_v2robot_capabilities_basic_control_capability_request_action import (
    PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class BasicControlCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBasicControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBasicControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBasicControlCapabilityClient
        """
        return self._raw_client

    def basic_robot_control(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allowed actions:

        - `start`
        - `stop`
        - `pause`
        - `home`

        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction]
            Robot action to perform

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.basic_control_capability import (
            PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.basic_control_capability.basic_robot_control(
            action=PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.START,
        )
        """
        _response = self._raw_client.basic_robot_control(action=action, request_options=request_options)
        return _response.data

    def get_various_capability_related_properties(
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
        client.basic_control_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncBasicControlCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBasicControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBasicControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBasicControlCapabilityClient
        """
        return self._raw_client

    async def basic_robot_control(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allowed actions:

        - `start`
        - `stop`
        - `pause`
        - `home`

        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction]
            Robot action to perform

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.basic_control_capability import (
            PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.basic_control_capability.basic_robot_control(
                action=PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.START,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.basic_robot_control(action=action, request_options=request_options)
        return _response.data

    async def get_various_capability_related_properties(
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
            await client.basic_control_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
