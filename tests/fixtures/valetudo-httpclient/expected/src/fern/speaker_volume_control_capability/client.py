

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSpeakerVolumeControlCapabilityClient, RawSpeakerVolumeControlCapabilityClient
from .types.get_api_v2robot_capabilities_speaker_volume_control_capability_response import (
    GetApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_speaker_volume_control_capability_request_action import (
    PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class SpeakerVolumeControlCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSpeakerVolumeControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSpeakerVolumeControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSpeakerVolumeControlCapabilityClient
        """
        return self._raw_client

    def get_speaker_volume(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.speaker_volume_control_capability.get_speaker_volume()
        """
        _response = self._raw_client.get_speaker_volume(request_options=request_options)
        return _response.data

    def set_speaker_volume(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction] = OMIT,
        value: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction]

        value : typing.Optional[float]
            Percentage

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
        client.speaker_volume_control_capability.set_speaker_volume()
        """
        _response = self._raw_client.set_speaker_volume(action=action, value=value, request_options=request_options)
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
        client.speaker_volume_control_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncSpeakerVolumeControlCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSpeakerVolumeControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSpeakerVolumeControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSpeakerVolumeControlCapabilityClient
        """
        return self._raw_client

    async def get_speaker_volume(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityResponse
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
            await client.speaker_volume_control_capability.get_speaker_volume()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_speaker_volume(request_options=request_options)
        return _response.data

    async def set_speaker_volume(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction] = OMIT,
        value: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction]

        value : typing.Optional[float]
            Percentage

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
            await client.speaker_volume_control_capability.set_speaker_volume()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_speaker_volume(
            action=action, value=value, request_options=request_options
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
            await client.speaker_volume_control_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
