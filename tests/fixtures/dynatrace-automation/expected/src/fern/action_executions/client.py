

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_execution import ActionExecution
from .raw_client import AsyncRawActionExecutionsClient, RawActionExecutionsClient


class ActionExecutionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActionExecutionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActionExecutionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActionExecutionsClient
        """
        return self._raw_client

    def get_action_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionExecution:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this action execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionExecution


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.action_executions.get_action_execution(
            id="id",
        )
        """
        _response = self._raw_client.get_action_execution(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_action_execution_log(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns the log output of a specific ActionExecution.

        Parameters
        ----------
        id : str
            A UUID string identifying this action execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.action_executions.get_action_execution_log(
            id="id",
        )
        """
        _response = self._raw_client.get_action_execution_log(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data


class AsyncActionExecutionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActionExecutionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActionExecutionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActionExecutionsClient
        """
        return self._raw_client

    async def get_action_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionExecution:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this action execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionExecution


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.action_executions.get_action_execution(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_action_execution(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_action_execution_log(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns the log output of a specific ActionExecution.

        Parameters
        ----------
        id : str
            A UUID string identifying this action execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.action_executions.get_action_execution_log(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_action_execution_log(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data
