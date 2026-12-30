

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDoNotDisturbCapabilityClient, RawDoNotDisturbCapabilityClient
from .types.get_api_v2robot_capabilities_do_not_disturb_capability_response import (
    GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_do_not_disturb_capability_request_end import (
    PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd,
)
from .types.put_api_v2robot_capabilities_do_not_disturb_capability_request_start import (
    PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart,
)


OMIT = typing.cast(typing.Any, ...)


class DoNotDisturbCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDoNotDisturbCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDoNotDisturbCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDoNotDisturbCapabilityClient
        """
        return self._raw_client

    def get_do_not_disturb_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.do_not_disturb_capability.get_do_not_disturb_configuration()
        """
        _response = self._raw_client.get_do_not_disturb_configuration(request_options=request_options)
        return _response.data

    def set_do_not_disturb_configuration(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        start: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart] = OMIT,
        end: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd] = OMIT,
        meta_data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        start : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart]

        end : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd]

        meta_data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.do_not_disturb_capability import (
            PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd,
            PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.do_not_disturb_capability.set_do_not_disturb_configuration(
            enabled=True,
            start=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart(
                hour=22,
                minute=0,
            ),
            end=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd(
                hour=8,
                minute=0,
            ),
            meta_data={"key": "value"},
        )
        """
        _response = self._raw_client.set_do_not_disturb_configuration(
            enabled=enabled, start=start, end=end, meta_data=meta_data, request_options=request_options
        )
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
        client.do_not_disturb_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncDoNotDisturbCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDoNotDisturbCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDoNotDisturbCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDoNotDisturbCapabilityClient
        """
        return self._raw_client

    async def get_do_not_disturb_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse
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
            await client.do_not_disturb_capability.get_do_not_disturb_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_do_not_disturb_configuration(request_options=request_options)
        return _response.data

    async def set_do_not_disturb_configuration(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        start: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart] = OMIT,
        end: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd] = OMIT,
        meta_data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        start : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart]

        end : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd]

        meta_data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.do_not_disturb_capability import (
            PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd,
            PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.do_not_disturb_capability.set_do_not_disturb_configuration(
                enabled=True,
                start=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart(
                    hour=22,
                    minute=0,
                ),
                end=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd(
                    hour=8,
                    minute=0,
                ),
                meta_data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_do_not_disturb_configuration(
            enabled=enabled, start=start, end=end, meta_data=meta_data, request_options=request_options
        )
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
            await client.do_not_disturb_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
