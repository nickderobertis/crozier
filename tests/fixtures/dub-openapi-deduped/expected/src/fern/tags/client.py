

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tag_schema import TagSchema
from .raw_client import AsyncRawTagsClient, RawTagsClient
from .types.create_tag_request_color import CreateTagRequestColor
from .types.delete_tag_response import DeleteTagResponse
from .types.update_tag_request_color import UpdateTagRequestColor


OMIT = typing.cast(typing.Any, ...)


class TagsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTagsClient
        """
        return self._raw_client

    def get_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagSchema]:
        """
        Retrieve a list of tags for the authenticated workspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagSchema]
            A list of tags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.get_tags()
        """
        _response = self._raw_client.get_tags(request_options=request_options)
        return _response.data

    def create_tag(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[CreateTagRequestColor] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagSchema:
        """
        Create a new tag for the authenticated workspace.

        Parameters
        ----------
        name : typing.Optional[str]
            The name of the tag to create.

        color : typing.Optional[CreateTagRequestColor]
            The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.

        tag : typing.Optional[str]
            The name of the tag to create.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagSchema
            The created tag

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.create_tag()
        """
        _response = self._raw_client.create_tag(name=name, color=color, tag=tag, request_options=request_options)
        return _response.data

    def delete_tag(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeleteTagResponse:
        """
        Delete a tag from the workspace. All existing links will still work, but they will no longer be associated with this tag.

        Parameters
        ----------
        id : str
            The ID of the tag to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTagResponse
            The deleted tag ID.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.delete_tag(
            id="id",
        )
        """
        _response = self._raw_client.delete_tag(id, request_options=request_options)
        return _response.data

    def update_tag(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[UpdateTagRequestColor] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagSchema:
        """
        Update a tag in the workspace.

        Parameters
        ----------
        id : str
            The ID of the tag to update.

        name : typing.Optional[str]
            The name of the tag to create.

        color : typing.Optional[UpdateTagRequestColor]
            The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.

        tag : typing.Optional[str]
            The name of the tag to create.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagSchema
            The updated tag.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.update_tag(
            id="id",
        )
        """
        _response = self._raw_client.update_tag(id, name=name, color=color, tag=tag, request_options=request_options)
        return _response.data


class AsyncTagsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTagsClient
        """
        return self._raw_client

    async def get_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagSchema]:
        """
        Retrieve a list of tags for the authenticated workspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagSchema]
            A list of tags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.get_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tags(request_options=request_options)
        return _response.data

    async def create_tag(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[CreateTagRequestColor] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagSchema:
        """
        Create a new tag for the authenticated workspace.

        Parameters
        ----------
        name : typing.Optional[str]
            The name of the tag to create.

        color : typing.Optional[CreateTagRequestColor]
            The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.

        tag : typing.Optional[str]
            The name of the tag to create.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagSchema
            The created tag

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.create_tag()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tag(name=name, color=color, tag=tag, request_options=request_options)
        return _response.data

    async def delete_tag(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteTagResponse:
        """
        Delete a tag from the workspace. All existing links will still work, but they will no longer be associated with this tag.

        Parameters
        ----------
        id : str
            The ID of the tag to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTagResponse
            The deleted tag ID.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.delete_tag(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tag(id, request_options=request_options)
        return _response.data

    async def update_tag(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[UpdateTagRequestColor] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagSchema:
        """
        Update a tag in the workspace.

        Parameters
        ----------
        id : str
            The ID of the tag to update.

        name : typing.Optional[str]
            The name of the tag to create.

        color : typing.Optional[UpdateTagRequestColor]
            The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.

        tag : typing.Optional[str]
            The name of the tag to create.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagSchema
            The updated tag.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.update_tag(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tag(
            id, name=name, color=color, tag=tag, request_options=request_options
        )
        return _response.data
