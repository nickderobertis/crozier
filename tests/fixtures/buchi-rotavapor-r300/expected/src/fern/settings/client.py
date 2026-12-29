

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.settings import Settings
from ..types.settings_cooling import SettingsCooling
from ..types.settings_display import SettingsDisplay
from ..types.settings_heating import SettingsHeating
from ..types.settings_lift import SettingsLift
from ..types.settings_network import SettingsNetwork
from ..types.settings_program import SettingsProgram
from ..types.settings_rotation import SettingsRotation
from ..types.settings_sounds import SettingsSounds
from ..types.settings_vacuum import SettingsVacuum
from .raw_client import AsyncRawSettingsClient, RawSettingsClient


OMIT = typing.cast(typing.Any, ...)


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def get_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> Settings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            Valid Settings response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.settings.get_settings()
        """
        _response = self._raw_client.get_settings(request_options=request_options)
        return _response.data

    def change_settings(
        self,
        *,
        network: typing.Optional[SettingsNetwork] = OMIT,
        display: typing.Optional[SettingsDisplay] = OMIT,
        sounds: typing.Optional[SettingsSounds] = OMIT,
        vacuum: typing.Optional[SettingsVacuum] = OMIT,
        rotation: typing.Optional[SettingsRotation] = OMIT,
        heating: typing.Optional[SettingsHeating] = OMIT,
        cooling: typing.Optional[SettingsCooling] = OMIT,
        lift: typing.Optional[SettingsLift] = OMIT,
        program: typing.Optional[SettingsProgram] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Settings:
        """
        This endpoint is used to change current instrument settings.

        Parameters
        ----------
        network : typing.Optional[SettingsNetwork]
            Network settings.

        display : typing.Optional[SettingsDisplay]
            Interface display settings.

        sounds : typing.Optional[SettingsSounds]
            Sound settings.

        vacuum : typing.Optional[SettingsVacuum]
            Vacuum related settings.

        rotation : typing.Optional[SettingsRotation]
            Rotation related settings.

        heating : typing.Optional[SettingsHeating]
            Heating related settings.

        cooling : typing.Optional[SettingsCooling]
            Cooling related settings.

        lift : typing.Optional[SettingsLift]
            Lift related settings.

        program : typing.Optional[SettingsProgram]
            Program related settings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            Valid Settings response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.settings.change_settings()
        """
        _response = self._raw_client.change_settings(
            network=network,
            display=display,
            sounds=sounds,
            vacuum=vacuum,
            rotation=rotation,
            heating=heating,
            cooling=cooling,
            lift=lift,
            program=program,
            request_options=request_options,
        )
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def get_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> Settings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            Valid Settings response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.settings.get_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_settings(request_options=request_options)
        return _response.data

    async def change_settings(
        self,
        *,
        network: typing.Optional[SettingsNetwork] = OMIT,
        display: typing.Optional[SettingsDisplay] = OMIT,
        sounds: typing.Optional[SettingsSounds] = OMIT,
        vacuum: typing.Optional[SettingsVacuum] = OMIT,
        rotation: typing.Optional[SettingsRotation] = OMIT,
        heating: typing.Optional[SettingsHeating] = OMIT,
        cooling: typing.Optional[SettingsCooling] = OMIT,
        lift: typing.Optional[SettingsLift] = OMIT,
        program: typing.Optional[SettingsProgram] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Settings:
        """
        This endpoint is used to change current instrument settings.

        Parameters
        ----------
        network : typing.Optional[SettingsNetwork]
            Network settings.

        display : typing.Optional[SettingsDisplay]
            Interface display settings.

        sounds : typing.Optional[SettingsSounds]
            Sound settings.

        vacuum : typing.Optional[SettingsVacuum]
            Vacuum related settings.

        rotation : typing.Optional[SettingsRotation]
            Rotation related settings.

        heating : typing.Optional[SettingsHeating]
            Heating related settings.

        cooling : typing.Optional[SettingsCooling]
            Cooling related settings.

        lift : typing.Optional[SettingsLift]
            Lift related settings.

        program : typing.Optional[SettingsProgram]
            Program related settings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            Valid Settings response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.settings.change_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.change_settings(
            network=network,
            display=display,
            sounds=sounds,
            vacuum=vacuum,
            rotation=rotation,
            heating=heating,
            cooling=cooling,
            lift=lift,
            program=program,
            request_options=request_options,
        )
        return _response.data
