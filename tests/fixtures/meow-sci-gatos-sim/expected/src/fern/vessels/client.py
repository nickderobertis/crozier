

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vessel_snapshot import VesselSnapshot
from ..types.vessel_telemetry import VesselTelemetry
from .raw_client import AsyncRawVesselsClient, RawVesselsClient


class VesselsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVesselsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVesselsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVesselsClient
        """
        return self._raw_client

    def list_vessels(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            The stable vehicle ids.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.vessels.list_vessels()
        """
        _response = self._raw_client.list_vessels(request_options=request_options)
        return _response.data

    def get_vessel(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> VesselSnapshot:
        """
        Parameters
        ----------
        id : str
            The stable vehicle id (or `active` for the controlled vessel, where accepted).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VesselSnapshot
            The full vessel record.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.vessels.get_vessel(
            id="id",
        )
        """
        _response = self._raw_client.get_vessel(id, request_options=request_options)
        return _response.data

    def get_vessel_telemetry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VesselTelemetry:
        """
        The curated, short-key telemetry doc — frozen as the SDK surface and byte-identical to the
        MQTT `gatos/vessels/{id}/telemetry` topic and the 9p `telemetry` file (minus the file's
        trailing newline).

        Parameters
        ----------
        id : str
            The stable vehicle id (or `active` for the controlled vessel, where accepted).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VesselTelemetry
            The compact telemetry document.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.vessels.get_vessel_telemetry(
            id="id",
        )
        """
        _response = self._raw_client.get_vessel_telemetry(id, request_options=request_options)
        return _response.data


class AsyncVesselsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVesselsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVesselsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVesselsClient
        """
        return self._raw_client

    async def list_vessels(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            The stable vehicle ids.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.vessels.list_vessels()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vessels(request_options=request_options)
        return _response.data

    async def get_vessel(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> VesselSnapshot:
        """
        Parameters
        ----------
        id : str
            The stable vehicle id (or `active` for the controlled vessel, where accepted).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VesselSnapshot
            The full vessel record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.vessels.get_vessel(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vessel(id, request_options=request_options)
        return _response.data

    async def get_vessel_telemetry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VesselTelemetry:
        """
        The curated, short-key telemetry doc — frozen as the SDK surface and byte-identical to the
        MQTT `gatos/vessels/{id}/telemetry` topic and the 9p `telemetry` file (minus the file's
        trailing newline).

        Parameters
        ----------
        id : str
            The stable vehicle id (or `active` for the controlled vessel, where accepted).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VesselTelemetry
            The compact telemetry document.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.vessels.get_vessel_telemetry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vessel_telemetry(id, request_options=request_options)
        return _response.data
