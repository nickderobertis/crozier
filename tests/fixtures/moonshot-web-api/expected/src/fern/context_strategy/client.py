

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawContextStrategyClient, RawContextStrategyClient


class ContextStrategyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContextStrategyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContextStrategyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContextStrategyClient
        """
        return self._raw_client

    def get_all_context_strategies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Retrieve all context strategies from the database.

        Args:
            context_strategy_service (ContextStrategyService): The service responsible for retrieving context strategies.

        Returns:
            list[dict]: A list of context strategies with details.

        Raises:
            HTTPException: An error with status code 404 if no context strategies are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.context_strategy.get_all_context_strategies()
        """
        _response = self._raw_client.get_all_context_strategies(request_options=request_options)
        return _response.data

    def get_all_context_strategies_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve all context strategies from the database.

        Args:
            context_strategy_service (ContextStrategyService): The service responsible for retrieving context strategies.

        Returns:
            list[str]: A list of context strategies.

        Raises:
            HTTPException: An error with status code 404 if no context strategies are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.context_strategy.get_all_context_strategies_name()
        """
        _response = self._raw_client.get_all_context_strategies_name(request_options=request_options)
        return _response.data

    def delete_context_strategy(
        self, ctx_strategy_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Delete a context strategy from the database by its name.

        Args:
            ctx_strategy_name (str): The name of the context strategy to delete.
            context_strategy_service (ContextStrategyService): The service responsible for deleting the context strategy.

        Returns:
            dict[str, bool]: A dictionary with a key 'success' indicating the result of the deletion operation.

        Raises:
            HTTPException: An error with status code 404 if the context strategy is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        ctx_strategy_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.context_strategy.delete_context_strategy(
            ctx_strategy_name="ctx_strategy_name",
        )
        """
        _response = self._raw_client.delete_context_strategy(ctx_strategy_name, request_options=request_options)
        return _response.data


class AsyncContextStrategyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContextStrategyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContextStrategyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContextStrategyClient
        """
        return self._raw_client

    async def get_all_context_strategies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Retrieve all context strategies from the database.

        Args:
            context_strategy_service (ContextStrategyService): The service responsible for retrieving context strategies.

        Returns:
            list[dict]: A list of context strategies with details.

        Raises:
            HTTPException: An error with status code 404 if no context strategies are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context_strategy.get_all_context_strategies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_context_strategies(request_options=request_options)
        return _response.data

    async def get_all_context_strategies_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve all context strategies from the database.

        Args:
            context_strategy_service (ContextStrategyService): The service responsible for retrieving context strategies.

        Returns:
            list[str]: A list of context strategies.

        Raises:
            HTTPException: An error with status code 404 if no context strategies are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context_strategy.get_all_context_strategies_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_context_strategies_name(request_options=request_options)
        return _response.data

    async def delete_context_strategy(
        self, ctx_strategy_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Delete a context strategy from the database by its name.

        Args:
            ctx_strategy_name (str): The name of the context strategy to delete.
            context_strategy_service (ContextStrategyService): The service responsible for deleting the context strategy.

        Returns:
            dict[str, bool]: A dictionary with a key 'success' indicating the result of the deletion operation.

        Raises:
            HTTPException: An error with status code 404 if the context strategy is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        ctx_strategy_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context_strategy.delete_context_strategy(
                ctx_strategy_name="ctx_strategy_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_context_strategy(ctx_strategy_name, request_options=request_options)
        return _response.data
