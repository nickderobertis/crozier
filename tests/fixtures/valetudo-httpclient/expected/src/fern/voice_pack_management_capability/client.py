

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawVoicePackManagementCapabilityClient, RawVoicePackManagementCapabilityClient
from .types.get_api_v2robot_capabilities_voice_pack_management_capability_response import (
    GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_voice_pack_management_capability_request_action import (
    PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class VoicePackManagementCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVoicePackManagementCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVoicePackManagementCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVoicePackManagementCapabilityClient
        """
        return self._raw_client

    def get_current_voice_pack_and_operation_status_if_any(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.voice_pack_management_capability.get_current_voice_pack_and_operation_status_if_any()
        """
        _response = self._raw_client.get_current_voice_pack_and_operation_status_if_any(request_options=request_options)
        return _response.data

    def set_voice_pack(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction] = OMIT,
        url: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        **Note:** the actual parameters and the voice pack format are highly dependent on the specific robot model.

        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction]

        url : typing.Optional[str]

        language : typing.Optional[str]

        hash : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.voice_pack_management_capability import (
            PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.voice_pack_management_capability.set_voice_pack(
            action=PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction.DOWNLOAD,
            url="http://host_or_ip/custom.tar.gz",
            language="cu",
            hash="md5md5md5md5md5md5md5md5md5md5md",
        )
        """
        _response = self._raw_client.set_voice_pack(
            action=action, url=url, language=language, hash=hash, request_options=request_options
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
        client.voice_pack_management_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncVoicePackManagementCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVoicePackManagementCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVoicePackManagementCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVoicePackManagementCapabilityClient
        """
        return self._raw_client

    async def get_current_voice_pack_and_operation_status_if_any(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse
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
            await client.voice_pack_management_capability.get_current_voice_pack_and_operation_status_if_any()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_voice_pack_and_operation_status_if_any(
            request_options=request_options
        )
        return _response.data

    async def set_voice_pack(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction] = OMIT,
        url: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        **Note:** the actual parameters and the voice pack format are highly dependent on the specific robot model.

        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction]

        url : typing.Optional[str]

        language : typing.Optional[str]

        hash : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.voice_pack_management_capability import (
            PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.voice_pack_management_capability.set_voice_pack(
                action=PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction.DOWNLOAD,
                url="http://host_or_ip/custom.tar.gz",
                language="cu",
                hash="md5md5md5md5md5md5md5md5md5md5md",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_voice_pack(
            action=action, url=url, language=language, hash=hash, request_options=request_options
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
            await client.voice_pack_management_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
