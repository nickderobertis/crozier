

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRunnerClient, RawRunnerClient


class RunnerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRunnerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRunnerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRunnerClient
        """
        return self._raw_client

    def get_all_runners(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[typing.Any]:
        """
        Retrieve all runners from the database.

        Args:
            runner_service (RunnerService): The service responsible for retrieving runners.

        Returns:
            list: A list of all runners.

        Raises:
            HTTPException: An error with status code 404 if no runners are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runner.get_all_runners()
        """
        _response = self._raw_client.get_all_runners(request_options=request_options)
        return _response.data

    def get_all_runner_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Any]:
        """
        Retrieve all runner names from the database.

        Args:
            runner_service (RunnerService): The service responsible for retrieving runner names.

        Returns:
            list: A list of all runner names.

        Raises:
            HTTPException: An error with status code 404 if no runner names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runner.get_all_runner_name()
        """
        _response = self._raw_client.get_all_runner_name(request_options=request_options)
        return _response.data

    def get_runner_by_id(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve a specific runner by their ID from the database.

        Args:
            runner_id (str): The unique identifier of the runner to retrieve.
            runner_service (RunnerService): The service responsible for retrieving the runner.

        Returns:
            dict: The runner information if found.

        Raises:
            HTTPException: An error with status code 404 if the runner is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runner.get_runner_by_id(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.get_runner_by_id(runner_id, request_options=request_options)
        return _response.data

    def delete_runner(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a specific runner by their ID from the database.

        Args:
            runner_id (str): The unique identifier of the runner to delete.
            runner_service (RunnerService): The service responsible for deleting the runner.

        Returns:
            dict: A message indicating the successful deletion of the runner.

        Raises:
            HTTPException: An error with status code 404 if the runner is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runner.delete_runner(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.delete_runner(runner_id, request_options=request_options)
        return _response.data

    def get_run_details_by_runner(
        self, runner_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the details of a specific run by a runner.

        Args:
            runner_id (str): The unique identifier of the runner.
            run_id (str): The unique identifier of the run.
            runner_service (RunnerService): The service responsible for retrieving run details.

        Returns:
            dict: The details of the run.

        Raises:
            HTTPException: An error with status code 404 if the run details are not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runner.get_run_details_by_runner(
            runner_id="runner_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.get_run_details_by_runner(runner_id, run_id, request_options=request_options)
        return _response.data

    def get_runs_id_in_runner(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[int]:
        """
        Retrieve a list of run identifiers associated with a specific runner.

        Args:
            runner_id (str): The unique identifier of the runner.
            runner_service (RunnerService): The service responsible for retrieving the list of runs.

        Returns:
            List[str]: A list of run identifiers.

        Raises:
            HTTPException: An error with status code 404 if no runs are found for the runner.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[int]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runner.get_runs_id_in_runner(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.get_runs_id_in_runner(runner_id, request_options=request_options)
        return _response.data


class AsyncRunnerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRunnerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRunnerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRunnerClient
        """
        return self._raw_client

    async def get_all_runners(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Any]:
        """
        Retrieve all runners from the database.

        Args:
            runner_service (RunnerService): The service responsible for retrieving runners.

        Returns:
            list: A list of all runners.

        Raises:
            HTTPException: An error with status code 404 if no runners are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runner.get_all_runners()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_runners(request_options=request_options)
        return _response.data

    async def get_all_runner_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Any]:
        """
        Retrieve all runner names from the database.

        Args:
            runner_service (RunnerService): The service responsible for retrieving runner names.

        Returns:
            list: A list of all runner names.

        Raises:
            HTTPException: An error with status code 404 if no runner names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runner.get_all_runner_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_runner_name(request_options=request_options)
        return _response.data

    async def get_runner_by_id(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve a specific runner by their ID from the database.

        Args:
            runner_id (str): The unique identifier of the runner to retrieve.
            runner_service (RunnerService): The service responsible for retrieving the runner.

        Returns:
            dict: The runner information if found.

        Raises:
            HTTPException: An error with status code 404 if the runner is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runner.get_runner_by_id(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_runner_by_id(runner_id, request_options=request_options)
        return _response.data

    async def delete_runner(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a specific runner by their ID from the database.

        Args:
            runner_id (str): The unique identifier of the runner to delete.
            runner_service (RunnerService): The service responsible for deleting the runner.

        Returns:
            dict: A message indicating the successful deletion of the runner.

        Raises:
            HTTPException: An error with status code 404 if the runner is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runner.delete_runner(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_runner(runner_id, request_options=request_options)
        return _response.data

    async def get_run_details_by_runner(
        self, runner_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the details of a specific run by a runner.

        Args:
            runner_id (str): The unique identifier of the runner.
            run_id (str): The unique identifier of the run.
            runner_service (RunnerService): The service responsible for retrieving run details.

        Returns:
            dict: The details of the run.

        Raises:
            HTTPException: An error with status code 404 if the run details are not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runner.get_run_details_by_runner(
                runner_id="runner_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_run_details_by_runner(runner_id, run_id, request_options=request_options)
        return _response.data

    async def get_runs_id_in_runner(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[int]:
        """
        Retrieve a list of run identifiers associated with a specific runner.

        Args:
            runner_id (str): The unique identifier of the runner.
            runner_service (RunnerService): The service responsible for retrieving the list of runs.

        Returns:
            List[str]: A list of run identifiers.

        Raises:
            HTTPException: An error with status code 404 if no runs are found for the runner.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[int]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runner.get_runs_id_in_runner(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_runs_id_in_runner(runner_id, request_options=request_options)
        return _response.data
