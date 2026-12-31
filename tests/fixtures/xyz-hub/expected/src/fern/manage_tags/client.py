

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tag import Tag
from .raw_client import AsyncRawManageTagsClient, RawManageTagsClient


OMIT = typing.cast(typing.Any, ...)


class ManageTagsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageTagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageTagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageTagsClient
        """
        return self._raw_client

    def list_tags(
        self,
        space_id: str,
        *,
        include_system_tags: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Tag]:
        """
        List tags available in the space.
        List can include system tags when includeSystemTags parameter is set to true.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        include_system_tags : typing.Optional[bool]
            If set to _true_, the tags which are marked as 'system tags' are included in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Tag]
            A list of tags response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_tags.list_tags(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.list_tags(
            space_id, include_system_tags=include_system_tags, request_options=request_options
        )
        return _response.data

    def create_tag(
        self,
        space_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        space_id: typing.Optional[str] = OMIT,
        version: typing.Optional[int] = OMIT,
        system: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tag:
        """
        Create a tag, which points to a version of the space.
        If a version is not provided when creating the tag, then the current HEAD version will be referenced.

        Parameters
        ----------
        space_id_ : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The tag ID.

        space_id : typing.Optional[str]
            The space ID for which the tag is registered.

        version : typing.Optional[int]
            The referenced version.

        system : typing.Optional[bool]
            The flag indicating the tag is a system tag and cannot be modified or deleted.

        description : typing.Optional[str]
            The description of the tag, must be less than 255 characters.

        author : typing.Optional[str]
            The author of the tag.

        created_at : typing.Optional[int]
            The timestamp of creation of the tag in millis.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_tags.create_tag(
            space_id_="spaceId",
        )
        """
        _response = self._raw_client.create_tag(
            space_id_,
            id=id,
            space_id=space_id,
            version=version,
            system=system,
            description=description,
            author=author,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

    def get_tag(self, space_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Tag:
        """
        Retrieves a tag.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        tag_id : str
            The id of the tag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_tags.get_tag(
            space_id="spaceId",
            tag_id="tagId",
        )
        """
        _response = self._raw_client.get_tag(space_id, tag_id, request_options=request_options)
        return _response.data

    def delete_tag(self, space_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Tag:
        """
        Deletes a tag.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        tag_id : str
            The id of the tag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_tags.delete_tag(
            space_id="spaceId",
            tag_id="tagId",
        )
        """
        _response = self._raw_client.delete_tag(space_id, tag_id, request_options=request_options)
        return _response.data

    def update_tag(
        self,
        space_id_: str,
        tag_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        space_id: typing.Optional[str] = OMIT,
        version: typing.Optional[int] = OMIT,
        system: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tag:
        """
        Update the version of a tag.

        Parameters
        ----------
        space_id_ : str
            The unique identifier of the space.

        tag_id : str
            The id of the tag.

        id : typing.Optional[str]
            The tag ID.

        space_id : typing.Optional[str]
            The space ID for which the tag is registered.

        version : typing.Optional[int]
            The referenced version.

        system : typing.Optional[bool]
            The flag indicating the tag is a system tag and cannot be modified or deleted.

        description : typing.Optional[str]
            The description of the tag, must be less than 255 characters.

        author : typing.Optional[str]
            The author of the tag.

        created_at : typing.Optional[int]
            The timestamp of creation of the tag in millis.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_tags.update_tag(
            space_id_="spaceId",
            tag_id="tagId",
        )
        """
        _response = self._raw_client.update_tag(
            space_id_,
            tag_id,
            id=id,
            space_id=space_id,
            version=version,
            system=system,
            description=description,
            author=author,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data


class AsyncManageTagsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageTagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageTagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageTagsClient
        """
        return self._raw_client

    async def list_tags(
        self,
        space_id: str,
        *,
        include_system_tags: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Tag]:
        """
        List tags available in the space.
        List can include system tags when includeSystemTags parameter is set to true.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        include_system_tags : typing.Optional[bool]
            If set to _true_, the tags which are marked as 'system tags' are included in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Tag]
            A list of tags response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_tags.list_tags(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tags(
            space_id, include_system_tags=include_system_tags, request_options=request_options
        )
        return _response.data

    async def create_tag(
        self,
        space_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        space_id: typing.Optional[str] = OMIT,
        version: typing.Optional[int] = OMIT,
        system: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tag:
        """
        Create a tag, which points to a version of the space.
        If a version is not provided when creating the tag, then the current HEAD version will be referenced.

        Parameters
        ----------
        space_id_ : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The tag ID.

        space_id : typing.Optional[str]
            The space ID for which the tag is registered.

        version : typing.Optional[int]
            The referenced version.

        system : typing.Optional[bool]
            The flag indicating the tag is a system tag and cannot be modified or deleted.

        description : typing.Optional[str]
            The description of the tag, must be less than 255 characters.

        author : typing.Optional[str]
            The author of the tag.

        created_at : typing.Optional[int]
            The timestamp of creation of the tag in millis.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_tags.create_tag(
                space_id_="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tag(
            space_id_,
            id=id,
            space_id=space_id,
            version=version,
            system=system,
            description=description,
            author=author,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

    async def get_tag(
        self, space_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Tag:
        """
        Retrieves a tag.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        tag_id : str
            The id of the tag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_tags.get_tag(
                space_id="spaceId",
                tag_id="tagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tag(space_id, tag_id, request_options=request_options)
        return _response.data

    async def delete_tag(
        self, space_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Tag:
        """
        Deletes a tag.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        tag_id : str
            The id of the tag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_tags.delete_tag(
                space_id="spaceId",
                tag_id="tagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tag(space_id, tag_id, request_options=request_options)
        return _response.data

    async def update_tag(
        self,
        space_id_: str,
        tag_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        space_id: typing.Optional[str] = OMIT,
        version: typing.Optional[int] = OMIT,
        system: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tag:
        """
        Update the version of a tag.

        Parameters
        ----------
        space_id_ : str
            The unique identifier of the space.

        tag_id : str
            The id of the tag.

        id : typing.Optional[str]
            The tag ID.

        space_id : typing.Optional[str]
            The space ID for which the tag is registered.

        version : typing.Optional[int]
            The referenced version.

        system : typing.Optional[bool]
            The flag indicating the tag is a system tag and cannot be modified or deleted.

        description : typing.Optional[str]
            The description of the tag, must be less than 255 characters.

        author : typing.Optional[str]
            The author of the tag.

        created_at : typing.Optional[int]
            The timestamp of creation of the tag in millis.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tag
            A tag response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_tags.update_tag(
                space_id_="spaceId",
                tag_id="tagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tag(
            space_id_,
            tag_id,
            id=id,
            space_id=space_id,
            version=version,
            system=system,
            description=description,
            author=author,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data
