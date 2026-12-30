

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAttackModulesClient, RawAttackModulesClient


class AttackModulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttackModulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttackModulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttackModulesClient
        """
        return self._raw_client

    def get_all_attack_module(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Retrieve all attack modules from the database.

        Args:
            am_service (AttackModuleService): The service responsible for fetching attack modules.

        Returns:
            list: A list of attack modules if successful.

        Raises:
            HTTPException: An error with status code 404 if attack modules file is not found.
            HTTPException: An error with status code 400 if there is a validation error with the request.
            HTTPException: An error with status code 500 for any other type of server-side error.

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
        client.attack_modules.get_all_attack_module()
        """
        _response = self._raw_client.get_all_attack_module(request_options=request_options)
        return _response.data

    def get_all_attack_module_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Any]:
        """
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
        client.attack_modules.get_all_attack_module_metadata()
        """
        _response = self._raw_client.get_all_attack_module_metadata(request_options=request_options)
        return _response.data


class AsyncAttackModulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttackModulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttackModulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttackModulesClient
        """
        return self._raw_client

    async def get_all_attack_module(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve all attack modules from the database.

        Args:
            am_service (AttackModuleService): The service responsible for fetching attack modules.

        Returns:
            list: A list of attack modules if successful.

        Raises:
            HTTPException: An error with status code 404 if attack modules file is not found.
            HTTPException: An error with status code 400 if there is a validation error with the request.
            HTTPException: An error with status code 500 for any other type of server-side error.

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
            await client.attack_modules.get_all_attack_module()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_attack_module(request_options=request_options)
        return _response.data

    async def get_all_attack_module_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Any]:
        """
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
            await client.attack_modules.get_all_attack_module_metadata()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_attack_module_metadata(request_options=request_options)
        return _response.data
