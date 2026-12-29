

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.add_action_response import AddActionResponse
from ..types.get_all_actions_response import GetAllActionsResponse
from ..types.key import Key
from .raw_client import AsyncRawActionsClient, RawActionsClient
from .types.add_action_request import AddActionRequest
from .types.update_action_request_body import UpdateActionRequestBody


OMIT = typing.cast(typing.Any, ...)


class ActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActionsClient
        """
        return self._raw_client

    def get_all_actions(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAllActionsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllActionsResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.actions.get_all_actions()
        """
        _response = self._raw_client.get_all_actions(request_options=request_options)
        return _response.data

    def add_action(
        self, *, request: AddActionRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AddActionResponse:
        """
        Parameters
        ----------
        request : AddActionRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddActionResponse
            Successful operation

        Examples
        --------
        from fern import AddActionCombineRequest, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.actions.add_action(
            request=AddActionCombineRequest(
                name="name",
                list_=["list"],
            ),
        )
        """
        _response = self._raw_client.add_action(request=request, request_options=request_options)
        return _response.data

    def update_action(
        self, action: str, *, request: UpdateActionRequestBody, request_options: typing.Optional[RequestOptions] = None
    ) -> Key:
        """
        Parameters
        ----------
        action : str
            ID of action

        request : UpdateActionRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful update operation

        Examples
        --------
        from fern import AddActionCombineRequest, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.actions.update_action(
            action="action",
            request=AddActionCombineRequest(
                name="name",
                list_=["list"],
            ),
        )
        """
        _response = self._raw_client.update_action(action, request=request, request_options=request_options)
        return _response.data

    def delete_action(self, action: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        action : str
            ID of the action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.actions.delete_action(
            action="action",
        )
        """
        _response = self._raw_client.delete_action(action, request_options=request_options)
        return _response.data


class AsyncActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActionsClient
        """
        return self._raw_client

    async def get_all_actions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllActionsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllActionsResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.get_all_actions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_actions(request_options=request_options)
        return _response.data

    async def add_action(
        self, *, request: AddActionRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AddActionResponse:
        """
        Parameters
        ----------
        request : AddActionRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddActionResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AddActionCombineRequest, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.add_action(
                request=AddActionCombineRequest(
                    name="name",
                    list_=["list"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_action(request=request, request_options=request_options)
        return _response.data

    async def update_action(
        self, action: str, *, request: UpdateActionRequestBody, request_options: typing.Optional[RequestOptions] = None
    ) -> Key:
        """
        Parameters
        ----------
        action : str
            ID of action

        request : UpdateActionRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful update operation

        Examples
        --------
        import asyncio

        from fern import AddActionCombineRequest, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.update_action(
                action="action",
                request=AddActionCombineRequest(
                    name="name",
                    list_=["list"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_action(action, request=request, request_options=request_options)
        return _response.data

    async def delete_action(self, action: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        action : str
            ID of the action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.delete_action(
                action="action",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_action(action, request_options=request_options)
        return _response.data
