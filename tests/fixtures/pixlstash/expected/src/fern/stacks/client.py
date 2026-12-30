

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stack_order_response import StackOrderResponse
from ..types.stack_response import StackResponse
from .raw_client import AsyncRawStacksClient, RawStacksClient


OMIT = typing.cast(typing.Any, ...)


class StacksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStacksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStacksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStacksClient
        """
        return self._raw_client

    def get_stack(self, stack_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> StackResponse:
        """
        Returns stack metadata and ordered picture ids for a stack.

        Parameters
        ----------
        stack_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.get_stack(
            stack_id=1,
        )
        """
        _response = self._raw_client.get_stack(stack_id, request_options=request_options)
        return _response.data

    def get_stack_pictures(
        self,
        stack_id: int,
        *,
        fields: typing.Optional[str] = None,
        include_deleted: typing.Optional[bool] = None,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Returns ordered picture payloads for a stack using grid or metadata field sets.

        Parameters
        ----------
        stack_id : int

        fields : typing.Optional[str]

        include_deleted : typing.Optional[bool]

        sort : typing.Optional[str]

        descending : typing.Optional[bool]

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
            token="YOUR_TOKEN",
        )
        client.stacks.get_stack_pictures(
            stack_id=1,
        )
        """
        _response = self._raw_client.get_stack_pictures(
            stack_id,
            fields=fields,
            include_deleted=include_deleted,
            sort=sort,
            descending=descending,
            request_options=request_options,
        )
        return _response.data

    def get_stack_for_picture(
        self, picture_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponse:
        """
        Returns the stack containing a picture, or null stack information when unstacked.

        Parameters
        ----------
        picture_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.get_stack_for_picture(
            picture_id=1,
        )
        """
        _response = self._raw_client.get_stack_for_picture(picture_id, request_options=request_options)
        return _response.data

    def create_stack(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponse:
        """
        Creates a new stack or reuses an existing compatible one and assigns provided pictures to it.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.create_stack(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_stack(request=request, request_options=request_options)
        return _response.data

    def reorder_stack(
        self,
        stack_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackOrderResponse:
        """
        Sets explicit order for all members in a stack using a complete ordered id list.

        Parameters
        ----------
        stack_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackOrderResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.reorder_stack(
            stack_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.reorder_stack(stack_id, request=request, request_options=request_options)
        return _response.data

    def add_stack_members(
        self,
        stack_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackResponse:
        """
        Adds pictures to an existing stack while preventing cross-stack membership conflicts.

        Parameters
        ----------
        stack_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.add_stack_members(
            stack_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.add_stack_members(stack_id, request=request, request_options=request_options)
        return _response.data

    def remove_stack_members(
        self,
        stack_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackResponse:
        """
        Removes pictures from a stack and deletes the stack when one or fewer members remain.

        Parameters
        ----------
        stack_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.remove_stack_members(
            stack_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.remove_stack_members(stack_id, request=request, request_options=request_options)
        return _response.data

    def set_member_position(
        self,
        stack_id: int,
        picture_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackOrderResponse:
        """
        Moves a single stack member to the given 0-based position, shifting all other members as needed.

        Parameters
        ----------
        stack_id : int

        picture_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackOrderResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stacks.set_member_position(
            stack_id=1,
            picture_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.set_member_position(
            stack_id, picture_id, request=request, request_options=request_options
        )
        return _response.data


class AsyncStacksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStacksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStacksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStacksClient
        """
        return self._raw_client

    async def get_stack(
        self, stack_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponse:
        """
        Returns stack metadata and ordered picture ids for a stack.

        Parameters
        ----------
        stack_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.get_stack(
                stack_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stack(stack_id, request_options=request_options)
        return _response.data

    async def get_stack_pictures(
        self,
        stack_id: int,
        *,
        fields: typing.Optional[str] = None,
        include_deleted: typing.Optional[bool] = None,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Returns ordered picture payloads for a stack using grid or metadata field sets.

        Parameters
        ----------
        stack_id : int

        fields : typing.Optional[str]

        include_deleted : typing.Optional[bool]

        sort : typing.Optional[str]

        descending : typing.Optional[bool]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.get_stack_pictures(
                stack_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stack_pictures(
            stack_id,
            fields=fields,
            include_deleted=include_deleted,
            sort=sort,
            descending=descending,
            request_options=request_options,
        )
        return _response.data

    async def get_stack_for_picture(
        self, picture_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponse:
        """
        Returns the stack containing a picture, or null stack information when unstacked.

        Parameters
        ----------
        picture_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.get_stack_for_picture(
                picture_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stack_for_picture(picture_id, request_options=request_options)
        return _response.data

    async def create_stack(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponse:
        """
        Creates a new stack or reuses an existing compatible one and assigns provided pictures to it.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.create_stack(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_stack(request=request, request_options=request_options)
        return _response.data

    async def reorder_stack(
        self,
        stack_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackOrderResponse:
        """
        Sets explicit order for all members in a stack using a complete ordered id list.

        Parameters
        ----------
        stack_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackOrderResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.reorder_stack(
                stack_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reorder_stack(stack_id, request=request, request_options=request_options)
        return _response.data

    async def add_stack_members(
        self,
        stack_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackResponse:
        """
        Adds pictures to an existing stack while preventing cross-stack membership conflicts.

        Parameters
        ----------
        stack_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.add_stack_members(
                stack_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_stack_members(stack_id, request=request, request_options=request_options)
        return _response.data

    async def remove_stack_members(
        self,
        stack_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackResponse:
        """
        Removes pictures from a stack and deletes the stack when one or fewer members remain.

        Parameters
        ----------
        stack_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.remove_stack_members(
                stack_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_stack_members(
            stack_id, request=request, request_options=request_options
        )
        return _response.data

    async def set_member_position(
        self,
        stack_id: int,
        picture_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackOrderResponse:
        """
        Moves a single stack member to the given 0-based position, shifting all other members as needed.

        Parameters
        ----------
        stack_id : int

        picture_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackOrderResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.set_member_position(
                stack_id=1,
                picture_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_member_position(
            stack_id, picture_id, request=request, request_options=request_options
        )
        return _response.data
