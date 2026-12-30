

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.benchmark_collection_type import BenchmarkCollectionType
from .raw_client import AsyncRawBenchmarkingClient, RawBenchmarkingClient


OMIT = typing.cast(typing.Any, ...)


class BenchmarkingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBenchmarkingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBenchmarkingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBenchmarkingClient
        """
        return self._raw_client

    def benchmark_executor(
        self,
        *,
        type: BenchmarkCollectionType,
        run_name: str,
        description: str,
        endpoints: typing.Sequence[str],
        inputs: typing.Sequence[str],
        num_of_prompts: int,
        random_seed: int,
        system_prompt: str,
        runner_processing_module: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Execute a benchmark test.

        Args:
            type (BenchmarkCollectionType): The type of benchmark to execute.
            data (BenchmarkRunnerDTO): The data required to execute the benchmark.
            benchmarking_service (BenchmarkingService, optional): The service that will execute the benchmark.

        Returns:
            dict: A dictionary with the 'id' key containing the ID of the created execution task.

        Raises:
            HTTPException: If the provided type is invalid (status code 400) or if the service fails to create
            and execute the benchmark (status code 500).

        Parameters
        ----------
        type : BenchmarkCollectionType

        run_name : str

        description : str

        endpoints : typing.Sequence[str]

        inputs : typing.Sequence[str]

        num_of_prompts : int

        random_seed : int

        system_prompt : str

        runner_processing_module : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import BenchmarkCollectionType, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.benchmarking.benchmark_executor(
            type=BenchmarkCollectionType.COOKBOOK,
            run_name="run_name",
            description="description",
            endpoints=["endpoints"],
            inputs=["inputs"],
            num_of_prompts=1,
            random_seed=1,
            system_prompt="system_prompt",
            runner_processing_module="runner_processing_module",
        )
        """
        _response = self._raw_client.benchmark_executor(
            type=type,
            run_name=run_name,
            description=description,
            endpoints=endpoints,
            inputs=inputs,
            num_of_prompts=num_of_prompts,
            random_seed=random_seed,
            system_prompt=system_prompt,
            runner_processing_module=runner_processing_module,
            request_options=request_options,
        )
        return _response.data

    def get_benchmark_progress(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Retrieve the progress status of all benchmarks.

        Args:
            benchmark_state (BenchmarkTestState, optional): The state service that tracks benchmark progress.

        Returns:
            The progress status of all benchmarks.

        Raises:
            HTTPException: If there is an error retrieving the progress status, with a status code indicating the
            nature of the error (404 for file not found, 400 for validation error).

        Parameters
        ----------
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
        client.benchmarking.get_benchmark_progress()
        """
        _response = self._raw_client.get_benchmark_progress(request_options=request_options)
        return _response.data

    def cancel_benchmark_executor(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Cancel a benchmark execution task.

        Args:
            runner_id (str): The ID of the runner executing the benchmark.
            benchmarking_service (BenchmarkingService): The service that will cancel the benchmark execution.

        Returns:
            None

        Raises:
            HTTPException: If the service is unable to cancel the benchmark, with a status code
            500 indicating an internal server error.

        Parameters
        ----------
        runner_id : str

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
        client.benchmarking.cancel_benchmark_executor(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.cancel_benchmark_executor(runner_id, request_options=request_options)
        return _response.data


class AsyncBenchmarkingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBenchmarkingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBenchmarkingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBenchmarkingClient
        """
        return self._raw_client

    async def benchmark_executor(
        self,
        *,
        type: BenchmarkCollectionType,
        run_name: str,
        description: str,
        endpoints: typing.Sequence[str],
        inputs: typing.Sequence[str],
        num_of_prompts: int,
        random_seed: int,
        system_prompt: str,
        runner_processing_module: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Execute a benchmark test.

        Args:
            type (BenchmarkCollectionType): The type of benchmark to execute.
            data (BenchmarkRunnerDTO): The data required to execute the benchmark.
            benchmarking_service (BenchmarkingService, optional): The service that will execute the benchmark.

        Returns:
            dict: A dictionary with the 'id' key containing the ID of the created execution task.

        Raises:
            HTTPException: If the provided type is invalid (status code 400) or if the service fails to create
            and execute the benchmark (status code 500).

        Parameters
        ----------
        type : BenchmarkCollectionType

        run_name : str

        description : str

        endpoints : typing.Sequence[str]

        inputs : typing.Sequence[str]

        num_of_prompts : int

        random_seed : int

        system_prompt : str

        runner_processing_module : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BenchmarkCollectionType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.benchmarking.benchmark_executor(
                type=BenchmarkCollectionType.COOKBOOK,
                run_name="run_name",
                description="description",
                endpoints=["endpoints"],
                inputs=["inputs"],
                num_of_prompts=1,
                random_seed=1,
                system_prompt="system_prompt",
                runner_processing_module="runner_processing_module",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.benchmark_executor(
            type=type,
            run_name=run_name,
            description=description,
            endpoints=endpoints,
            inputs=inputs,
            num_of_prompts=num_of_prompts,
            random_seed=random_seed,
            system_prompt=system_prompt,
            runner_processing_module=runner_processing_module,
            request_options=request_options,
        )
        return _response.data

    async def get_benchmark_progress(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Retrieve the progress status of all benchmarks.

        Args:
            benchmark_state (BenchmarkTestState, optional): The state service that tracks benchmark progress.

        Returns:
            The progress status of all benchmarks.

        Raises:
            HTTPException: If there is an error retrieving the progress status, with a status code indicating the
            nature of the error (404 for file not found, 400 for validation error).

        Parameters
        ----------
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
            await client.benchmarking.get_benchmark_progress()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_benchmark_progress(request_options=request_options)
        return _response.data

    async def cancel_benchmark_executor(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Cancel a benchmark execution task.

        Args:
            runner_id (str): The ID of the runner executing the benchmark.
            benchmarking_service (BenchmarkingService): The service that will cancel the benchmark execution.

        Returns:
            None

        Raises:
            HTTPException: If the service is unable to cancel the benchmark, with a status code
            500 indicating an internal server error.

        Parameters
        ----------
        runner_id : str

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
            await client.benchmarking.cancel_benchmark_executor(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_benchmark_executor(runner_id, request_options=request_options)
        return _response.data
