

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.add_trigger_request_criteria import AddTriggerRequestCriteria
from ..types.add_trigger_response import AddTriggerResponse
from ..types.get_all_triggers_response import GetAllTriggersResponse
from .raw_client import AsyncRawTriggersClient, RawTriggersClient


OMIT = typing.cast(typing.Any, ...)


class TriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTriggersClient
        """
        return self._raw_client

    def get_all_triggers(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAllTriggersResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllTriggersResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.get_all_triggers()
        """
        _response = self._raw_client.get_all_triggers(request_options=request_options)
        return _response.data

    def add_trigger(
        self, *, name: str, criteria: AddTriggerRequestCriteria, request_options: typing.Optional[RequestOptions] = None
    ) -> AddTriggerResponse:
        """


        Parameters
        ----------
        name : str

        criteria : AddTriggerRequestCriteria

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddTriggerResponse
            successful add operation

        Examples
        --------
        from fern import Criteria, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.add_trigger(
            name="name",
            criteria=Criteria(),
        )
        """
        _response = self._raw_client.add_trigger(name=name, criteria=criteria, request_options=request_options)
        return _response.data

    def update_trigger(
        self,
        trigger: str,
        *,
        name: str,
        criteria: AddTriggerRequestCriteria,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        trigger : str
            ID of the trigger

        name : str

        criteria : AddTriggerRequestCriteria

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import Criteria, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.update_trigger(
            trigger="trigger",
            name="name",
            criteria=Criteria(),
        )
        """
        _response = self._raw_client.update_trigger(
            trigger, name=name, criteria=criteria, request_options=request_options
        )
        return _response.data

    def delete_trigger(self, trigger: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        trigger : str
            ID of the trigger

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
        client.triggers.delete_trigger(
            trigger="trigger",
        )
        """
        _response = self._raw_client.delete_trigger(trigger, request_options=request_options)
        return _response.data


class AsyncTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTriggersClient
        """
        return self._raw_client

    async def get_all_triggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllTriggersResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllTriggersResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.get_all_triggers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_triggers(request_options=request_options)
        return _response.data

    async def add_trigger(
        self, *, name: str, criteria: AddTriggerRequestCriteria, request_options: typing.Optional[RequestOptions] = None
    ) -> AddTriggerResponse:
        """


        Parameters
        ----------
        name : str

        criteria : AddTriggerRequestCriteria

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddTriggerResponse
            successful add operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Criteria

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.add_trigger(
                name="name",
                criteria=Criteria(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_trigger(name=name, criteria=criteria, request_options=request_options)
        return _response.data

    async def update_trigger(
        self,
        trigger: str,
        *,
        name: str,
        criteria: AddTriggerRequestCriteria,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        trigger : str
            ID of the trigger

        name : str

        criteria : AddTriggerRequestCriteria

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Criteria

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.update_trigger(
                trigger="trigger",
                name="name",
                criteria=Criteria(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_trigger(
            trigger, name=name, criteria=criteria, request_options=request_options
        )
        return _response.data

    async def delete_trigger(self, trigger: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        trigger : str
            ID of the trigger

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
            await client.triggers.delete_trigger(
                trigger="trigger",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_trigger(trigger, request_options=request_options)
        return _response.data
