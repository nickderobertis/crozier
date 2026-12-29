

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.process import Process
from ..types.process_cooling import ProcessCooling
from ..types.process_global_status import ProcessGlobalStatus
from ..types.process_heating import ProcessHeating
from ..types.process_lift import ProcessLift
from ..types.process_program import ProcessProgram
from ..types.process_rotation import ProcessRotation
from ..types.process_vacuum import ProcessVacuum
from .raw_client import AsyncRawProcessClient, RawProcessClient


OMIT = typing.cast(typing.Any, ...)


class ProcessClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProcessClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProcessClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProcessClient
        """
        return self._raw_client

    def get_process(self, *, request_options: typing.Optional[RequestOptions] = None) -> Process:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Process
            Valid Process response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.process.get_process()
        """
        _response = self._raw_client.get_process(request_options=request_options)
        return _response.data

    def change_process(
        self,
        *,
        heating: typing.Optional[ProcessHeating] = OMIT,
        cooling: typing.Optional[ProcessCooling] = OMIT,
        vacuum: typing.Optional[ProcessVacuum] = OMIT,
        rotation: typing.Optional[ProcessRotation] = OMIT,
        lift: typing.Optional[ProcessLift] = OMIT,
        program: typing.Optional[ProcessProgram] = OMIT,
        global_status: typing.Optional[ProcessGlobalStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Process:
        """
        Parameters
        ----------
        heating : typing.Optional[ProcessHeating]
            Heating related parameters

        cooling : typing.Optional[ProcessCooling]
            Cooling related parameters

        vacuum : typing.Optional[ProcessVacuum]
            Vacuum related parameters.

        rotation : typing.Optional[ProcessRotation]
            Rotation related parameters

        lift : typing.Optional[ProcessLift]
            Evaporating flask lift related parameters.

        program : typing.Optional[ProcessProgram]
            The program currently in use.

        global_status : typing.Optional[ProcessGlobalStatus]
            Global instrument status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Process
            Valid Process response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.process.change_process()
        """
        _response = self._raw_client.change_process(
            heating=heating,
            cooling=cooling,
            vacuum=vacuum,
            rotation=rotation,
            lift=lift,
            program=program,
            global_status=global_status,
            request_options=request_options,
        )
        return _response.data


class AsyncProcessClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProcessClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProcessClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProcessClient
        """
        return self._raw_client

    async def get_process(self, *, request_options: typing.Optional[RequestOptions] = None) -> Process:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Process
            Valid Process response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.process.get_process()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_process(request_options=request_options)
        return _response.data

    async def change_process(
        self,
        *,
        heating: typing.Optional[ProcessHeating] = OMIT,
        cooling: typing.Optional[ProcessCooling] = OMIT,
        vacuum: typing.Optional[ProcessVacuum] = OMIT,
        rotation: typing.Optional[ProcessRotation] = OMIT,
        lift: typing.Optional[ProcessLift] = OMIT,
        program: typing.Optional[ProcessProgram] = OMIT,
        global_status: typing.Optional[ProcessGlobalStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Process:
        """
        Parameters
        ----------
        heating : typing.Optional[ProcessHeating]
            Heating related parameters

        cooling : typing.Optional[ProcessCooling]
            Cooling related parameters

        vacuum : typing.Optional[ProcessVacuum]
            Vacuum related parameters.

        rotation : typing.Optional[ProcessRotation]
            Rotation related parameters

        lift : typing.Optional[ProcessLift]
            Evaporating flask lift related parameters.

        program : typing.Optional[ProcessProgram]
            The program currently in use.

        global_status : typing.Optional[ProcessGlobalStatus]
            Global instrument status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Process
            Valid Process response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.process.change_process()


        asyncio.run(main())
        """
        _response = await self._raw_client.change_process(
            heating=heating,
            cooling=cooling,
            vacuum=vacuum,
            rotation=rotation,
            lift=lift,
            program=program,
            global_status=global_status,
            request_options=request_options,
        )
        return _response.data
