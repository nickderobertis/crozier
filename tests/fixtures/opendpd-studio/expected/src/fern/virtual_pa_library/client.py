

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.generator_dataset_response import GeneratorDatasetResponse
from ..types.virtual_pa_model import VirtualPaModel
from ..types.virtual_pa_simulation import VirtualPaSimulation
from .raw_client import AsyncRawVirtualPaLibraryClient, RawVirtualPaLibraryClient


OMIT = typing.cast(typing.Any, ...)


class VirtualPaLibraryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVirtualPaLibraryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVirtualPaLibraryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVirtualPaLibraryClient
        """
        return self._raw_client

    def simulate_dataset(
        self,
        *,
        input_signal_ids: typing.Sequence[str],
        model_id: str,
        dataset_name: typing.Optional[str] = OMIT,
        parameters: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneratorDatasetResponse:
        """
        Parameters
        ----------
        input_signal_ids : typing.Sequence[str]

        model_id : str

        dataset_name : typing.Optional[str]

        parameters : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratorDatasetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_pa_library.simulate_dataset(
            input_signal_ids=["input_signal_ids"],
            model_id="model_id",
        )
        """
        _response = self._raw_client.simulate_dataset(
            input_signal_ids=input_signal_ids,
            model_id=model_id,
            dataset_name=dataset_name,
            parameters=parameters,
            request_options=request_options,
        )
        return _response.data

    def models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[VirtualPaModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VirtualPaModel]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_pa_library.models()
        """
        _response = self._raw_client.models(request_options=request_options)
        return _response.data

    def simulate(
        self,
        *,
        input_signal_id: str,
        model_id: str,
        parameters: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VirtualPaSimulation:
        """
        Parameters
        ----------
        input_signal_id : str

        model_id : str

        parameters : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VirtualPaSimulation
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_pa_library.simulate(
            input_signal_id="input_signal_id",
            model_id="model_id",
        )
        """
        _response = self._raw_client.simulate(
            input_signal_id=input_signal_id, model_id=model_id, parameters=parameters, request_options=request_options
        )
        return _response.data

    def simulation(
        self, simulation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VirtualPaSimulation:
        """
        Parameters
        ----------
        simulation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VirtualPaSimulation
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_pa_library.simulation(
            simulation_id="simulation_id",
        )
        """
        _response = self._raw_client.simulation(simulation_id, request_options=request_options)
        return _response.data

    def dataset(
        self,
        simulation_id: str,
        *,
        dataset_id: str,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        train_ratio: typing.Optional[float] = OMIT,
        val_ratio: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneratorDatasetResponse:
        """
        Parameters
        ----------
        simulation_id : str

        dataset_id : str

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        train_ratio : typing.Optional[float]

        val_ratio : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratorDatasetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_pa_library.dataset(
            simulation_id="simulation_id",
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset(
            simulation_id,
            dataset_id=dataset_id,
            display_name=display_name,
            guard_samples=guard_samples,
            train_ratio=train_ratio,
            val_ratio=val_ratio,
            request_options=request_options,
        )
        return _response.data

    def download(
        self, simulation_id: str, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        simulation_id : str

        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_pa_library.download(
            simulation_id="simulation_id",
            filename="filename",
        )
        """
        _response = self._raw_client.download(simulation_id, filename, request_options=request_options)
        return _response.data


class AsyncVirtualPaLibraryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVirtualPaLibraryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVirtualPaLibraryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVirtualPaLibraryClient
        """
        return self._raw_client

    async def simulate_dataset(
        self,
        *,
        input_signal_ids: typing.Sequence[str],
        model_id: str,
        dataset_name: typing.Optional[str] = OMIT,
        parameters: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneratorDatasetResponse:
        """
        Parameters
        ----------
        input_signal_ids : typing.Sequence[str]

        model_id : str

        dataset_name : typing.Optional[str]

        parameters : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratorDatasetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_pa_library.simulate_dataset(
                input_signal_ids=["input_signal_ids"],
                model_id="model_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.simulate_dataset(
            input_signal_ids=input_signal_ids,
            model_id=model_id,
            dataset_name=dataset_name,
            parameters=parameters,
            request_options=request_options,
        )
        return _response.data

    async def models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[VirtualPaModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VirtualPaModel]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_pa_library.models()


        asyncio.run(main())
        """
        _response = await self._raw_client.models(request_options=request_options)
        return _response.data

    async def simulate(
        self,
        *,
        input_signal_id: str,
        model_id: str,
        parameters: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VirtualPaSimulation:
        """
        Parameters
        ----------
        input_signal_id : str

        model_id : str

        parameters : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VirtualPaSimulation
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_pa_library.simulate(
                input_signal_id="input_signal_id",
                model_id="model_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.simulate(
            input_signal_id=input_signal_id, model_id=model_id, parameters=parameters, request_options=request_options
        )
        return _response.data

    async def simulation(
        self, simulation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VirtualPaSimulation:
        """
        Parameters
        ----------
        simulation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VirtualPaSimulation
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_pa_library.simulation(
                simulation_id="simulation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.simulation(simulation_id, request_options=request_options)
        return _response.data

    async def dataset(
        self,
        simulation_id: str,
        *,
        dataset_id: str,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        train_ratio: typing.Optional[float] = OMIT,
        val_ratio: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneratorDatasetResponse:
        """
        Parameters
        ----------
        simulation_id : str

        dataset_id : str

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        train_ratio : typing.Optional[float]

        val_ratio : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratorDatasetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_pa_library.dataset(
                simulation_id="simulation_id",
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset(
            simulation_id,
            dataset_id=dataset_id,
            display_name=display_name,
            guard_samples=guard_samples,
            train_ratio=train_ratio,
            val_ratio=val_ratio,
            request_options=request_options,
        )
        return _response.data

    async def download(
        self, simulation_id: str, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        simulation_id : str

        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_pa_library.download(
                simulation_id="simulation_id",
                filename="filename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download(simulation_id, filename, request_options=request_options)
        return _response.data
