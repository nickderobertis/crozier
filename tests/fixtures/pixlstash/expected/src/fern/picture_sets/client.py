

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.picture_set_add_picture_response import PictureSetAddPictureResponse
from ..types.picture_set_bulk_add_response import PictureSetBulkAddResponse
from ..types.picture_set_bulk_replace_response import PictureSetBulkReplaceResponse
from ..types.picture_set_create_response import PictureSetCreateResponse
from ..types.picture_set_delete_response import PictureSetDeleteResponse
from ..types.picture_set_members_response import PictureSetMembersResponse
from ..types.picture_set_pictures_response import PictureSetPicturesResponse
from ..types.picture_set_remove_picture_response import PictureSetRemovePictureResponse
from ..types.picture_set_response import PictureSetResponse
from ..types.picture_set_update_response import PictureSetUpdateResponse
from .raw_client import AsyncRawPictureSetsClient, RawPictureSetsClient


OMIT = typing.cast(typing.Any, ...)


class PictureSetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPictureSetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPictureSetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPictureSetsClient
        """
        return self._raw_client

    def get_picture_sets(
        self, *, project_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PictureSetResponse]:
        """
        Returns picture sets with visible member counts, top pictures, and thumbnail URLs.

        Parameters
        ----------
        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PictureSetResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.get_picture_sets()
        """
        _response = self._raw_client.get_picture_sets(project_id=project_id, request_options=request_options)
        return _response.data

    def create_picture_set(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetCreateResponse:
        """
        Creates a new picture set with name and optional description.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetCreateResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.create_picture_set(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_picture_set(request=request, request_options=request_options)
        return _response.data

    def get_picture_set_by_name(
        self, project_name: str, picture_set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetResponse:
        """
        Returns picture set metadata for a named set within a named project.

        Parameters
        ----------
        project_name : str

        picture_set_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.get_picture_set_by_name(
            project_name="example",
            picture_set_name="example",
        )
        """
        _response = self._raw_client.get_picture_set_by_name(
            project_name, picture_set_name, request_options=request_options
        )
        return _response.data

    def get_batch_membership(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        include_deleted: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Given a list of picture IDs, returns a map of set_id → [picture_ids] for every set that contains at least one of the requested pictures. Also expands stack siblings so all stack members are considered. Used by the AddToSet menu to load membership in a single request.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        include_deleted : typing.Optional[bool]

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
            token="YOUR_TOKEN",
        )
        client.picture_sets.get_batch_membership()
        """
        _response = self._raw_client.get_batch_membership(
            picture_ids=picture_ids, include_deleted=include_deleted, request_options=request_options
        )
        return _response.data

    def get_picture_set_thumbnail(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Returns or generates a cached composite thumbnail representing top-scoring pictures in a set.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.get_picture_set_thumbnail(
            id=1,
        )
        """
        with self._raw_client.get_picture_set_thumbnail(id, request_options=request_options) as r:
            yield from r.data

    def get_picture_set(
        self,
        id: int,
        *,
        info: typing.Optional[bool] = None,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        expand_stacks: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureSetPicturesResponse:
        """
        Returns set metadata or member pictures with optional sort, format, and character-likeness/smart-score modes. By default only the stack leader picture is returned for each stack. Pass expand_stacks=true to receive every picture in every stack.

        Parameters
        ----------
        id : int

        info : typing.Optional[bool]

        sort : typing.Optional[str]

        descending : typing.Optional[bool]

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        character_id : typing.Optional[str]

        reference_character_id : typing.Optional[str]

        project_id : typing.Optional[str]

        fields : typing.Optional[str]

        min_score : typing.Optional[int]

        max_score : typing.Optional[int]

        smart_score_bucket : typing.Optional[str]

        resolution_bucket : typing.Optional[str]

        expand_stacks : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetPicturesResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.get_picture_set(
            id=1,
        )
        """
        _response = self._raw_client.get_picture_set(
            id,
            info=info,
            sort=sort,
            descending=descending,
            format=format,
            character_id=character_id,
            reference_character_id=reference_character_id,
            project_id=project_id,
            fields=fields,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            expand_stacks=expand_stacks,
            request_options=request_options,
        )
        return _response.data

    def delete_picture_set(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetDeleteResponse:
        """
        Deletes a picture set and all its membership links.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.delete_picture_set(
            id=1,
        )
        """
        _response = self._raw_client.delete_picture_set(id, request_options=request_options)
        return _response.data

    def update_picture_set(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetUpdateResponse:
        """
        Updates picture set name and/or description.

        Parameters
        ----------
        id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetUpdateResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.update_picture_set(
            id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_picture_set(id, request=request, request_options=request_options)
        return _response.data

    def get_picture_set_pictures(
        self,
        id: int,
        *,
        include_deleted: typing.Optional[bool] = None,
        expand_stacks: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureSetMembersResponse:
        """
        Returns unique picture ids that belong to a set, with optional deleted inclusion. By default only explicitly stored members are returned. Pass expand_stacks=true to also include all stack siblings of any member, which is useful for checking whether a stack is part of the set.

        Parameters
        ----------
        id : int

        include_deleted : typing.Optional[bool]

        expand_stacks : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetMembersResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.get_picture_set_pictures(
            id=1,
        )
        """
        _response = self._raw_client.get_picture_set_pictures(
            id, include_deleted=include_deleted, expand_stacks=expand_stacks, request_options=request_options
        )
        return _response.data

    def bulk_add_pictures_to_set(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetBulkAddResponse:
        """
        Adds a batch of pictures to a set (non-destructive). Skips pictures already in the set.

        Parameters
        ----------
        id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetBulkAddResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.bulk_add_pictures_to_set(
            id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.bulk_add_pictures_to_set(id, request=request, request_options=request_options)
        return _response.data

    def bulk_replace_pictures_in_set(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetBulkReplaceResponse:
        """
        Atomically replaces the entire member list of a set. All existing members are removed and the provided picture ids become the new members.

        Parameters
        ----------
        id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetBulkReplaceResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.bulk_replace_pictures_in_set(
            id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.bulk_replace_pictures_in_set(id, request=request, request_options=request_options)
        return _response.data

    def add_picture_to_set(
        self, id: int, picture_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetAddPictureResponse:
        """
        Adds one picture to a set when the set and picture are valid and membership does not already exist.

        Parameters
        ----------
        id : int

        picture_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetAddPictureResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.add_picture_to_set(
            id=1,
            picture_id="1",
        )
        """
        _response = self._raw_client.add_picture_to_set(id, picture_id, request_options=request_options)
        return _response.data

    def remove_picture_from_set(
        self, id: int, picture_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetRemovePictureResponse:
        """
        Removes one picture membership from a picture set.

        Parameters
        ----------
        id : int

        picture_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetRemovePictureResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.picture_sets.remove_picture_from_set(
            id=1,
            picture_id="1",
        )
        """
        _response = self._raw_client.remove_picture_from_set(id, picture_id, request_options=request_options)
        return _response.data


class AsyncPictureSetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPictureSetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPictureSetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPictureSetsClient
        """
        return self._raw_client

    async def get_picture_sets(
        self, *, project_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PictureSetResponse]:
        """
        Returns picture sets with visible member counts, top pictures, and thumbnail URLs.

        Parameters
        ----------
        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PictureSetResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.get_picture_sets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_picture_sets(project_id=project_id, request_options=request_options)
        return _response.data

    async def create_picture_set(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetCreateResponse:
        """
        Creates a new picture set with name and optional description.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetCreateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.create_picture_set(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_picture_set(request=request, request_options=request_options)
        return _response.data

    async def get_picture_set_by_name(
        self, project_name: str, picture_set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetResponse:
        """
        Returns picture set metadata for a named set within a named project.

        Parameters
        ----------
        project_name : str

        picture_set_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.get_picture_set_by_name(
                project_name="example",
                picture_set_name="example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_picture_set_by_name(
            project_name, picture_set_name, request_options=request_options
        )
        return _response.data

    async def get_batch_membership(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        include_deleted: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Given a list of picture IDs, returns a map of set_id → [picture_ids] for every set that contains at least one of the requested pictures. Also expands stack siblings so all stack members are considered. Used by the AddToSet menu to load membership in a single request.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        include_deleted : typing.Optional[bool]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.get_batch_membership()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_batch_membership(
            picture_ids=picture_ids, include_deleted=include_deleted, request_options=request_options
        )
        return _response.data

    async def get_picture_set_thumbnail(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns or generates a cached composite thumbnail representing top-scoring pictures in a set.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.get_picture_set_thumbnail(
                id=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_picture_set_thumbnail(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_picture_set(
        self,
        id: int,
        *,
        info: typing.Optional[bool] = None,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        expand_stacks: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureSetPicturesResponse:
        """
        Returns set metadata or member pictures with optional sort, format, and character-likeness/smart-score modes. By default only the stack leader picture is returned for each stack. Pass expand_stacks=true to receive every picture in every stack.

        Parameters
        ----------
        id : int

        info : typing.Optional[bool]

        sort : typing.Optional[str]

        descending : typing.Optional[bool]

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        character_id : typing.Optional[str]

        reference_character_id : typing.Optional[str]

        project_id : typing.Optional[str]

        fields : typing.Optional[str]

        min_score : typing.Optional[int]

        max_score : typing.Optional[int]

        smart_score_bucket : typing.Optional[str]

        resolution_bucket : typing.Optional[str]

        expand_stacks : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetPicturesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.get_picture_set(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_picture_set(
            id,
            info=info,
            sort=sort,
            descending=descending,
            format=format,
            character_id=character_id,
            reference_character_id=reference_character_id,
            project_id=project_id,
            fields=fields,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            expand_stacks=expand_stacks,
            request_options=request_options,
        )
        return _response.data

    async def delete_picture_set(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetDeleteResponse:
        """
        Deletes a picture set and all its membership links.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.delete_picture_set(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_picture_set(id, request_options=request_options)
        return _response.data

    async def update_picture_set(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetUpdateResponse:
        """
        Updates picture set name and/or description.

        Parameters
        ----------
        id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetUpdateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.update_picture_set(
                id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_picture_set(id, request=request, request_options=request_options)
        return _response.data

    async def get_picture_set_pictures(
        self,
        id: int,
        *,
        include_deleted: typing.Optional[bool] = None,
        expand_stacks: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureSetMembersResponse:
        """
        Returns unique picture ids that belong to a set, with optional deleted inclusion. By default only explicitly stored members are returned. Pass expand_stacks=true to also include all stack siblings of any member, which is useful for checking whether a stack is part of the set.

        Parameters
        ----------
        id : int

        include_deleted : typing.Optional[bool]

        expand_stacks : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetMembersResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.get_picture_set_pictures(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_picture_set_pictures(
            id, include_deleted=include_deleted, expand_stacks=expand_stacks, request_options=request_options
        )
        return _response.data

    async def bulk_add_pictures_to_set(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetBulkAddResponse:
        """
        Adds a batch of pictures to a set (non-destructive). Skips pictures already in the set.

        Parameters
        ----------
        id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetBulkAddResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.bulk_add_pictures_to_set(
                id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_add_pictures_to_set(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def bulk_replace_pictures_in_set(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetBulkReplaceResponse:
        """
        Atomically replaces the entire member list of a set. All existing members are removed and the provided picture ids become the new members.

        Parameters
        ----------
        id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetBulkReplaceResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.bulk_replace_pictures_in_set(
                id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_replace_pictures_in_set(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def add_picture_to_set(
        self, id: int, picture_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetAddPictureResponse:
        """
        Adds one picture to a set when the set and picture are valid and membership does not already exist.

        Parameters
        ----------
        id : int

        picture_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetAddPictureResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.add_picture_to_set(
                id=1,
                picture_id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_picture_to_set(id, picture_id, request_options=request_options)
        return _response.data

    async def remove_picture_from_set(
        self, id: int, picture_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureSetRemovePictureResponse:
        """
        Removes one picture membership from a picture set.

        Parameters
        ----------
        id : int

        picture_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureSetRemovePictureResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.picture_sets.remove_picture_from_set(
                id=1,
                picture_id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_picture_from_set(id, picture_id, request_options=request_options)
        return _response.data
