

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.character_delete_response import CharacterDeleteResponse
from ..types.character_face_assignment_response import CharacterFaceAssignmentResponse
from ..types.character_likeness_result_response import CharacterLikenessResultResponse
from ..types.character_list_item_response import CharacterListItemResponse
from ..types.character_membership_response import CharacterMembershipResponse
from ..types.character_mutation_response import CharacterMutationResponse
from ..types.character_reference_pictures_response import CharacterReferencePicturesResponse
from ..types.character_response import CharacterResponse
from ..types.character_summary_response import CharacterSummaryResponse
from .raw_client import AsyncRawCharactersClient, RawCharactersClient


OMIT = typing.cast(typing.Any, ...)


class CharactersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCharactersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCharactersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCharactersClient
        """
        return self._raw_client

    def get_characters_summary(
        self,
        id: str,
        *,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterSummaryResponse:
        """
        Returns summary counts and thumbnail reference for ALL, UNASSIGNED, SCRAPHEAP, or a specific character id.

        Parameters
        ----------
        id : str

        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterSummaryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.get_characters_summary(
            id="1",
        )
        """
        _response = self._raw_client.get_characters_summary(id, project_id=project_id, request_options=request_options)
        return _response.data

    def get_character_reference_pictures(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterReferencePicturesResponse:
        """
        Returns picture ids selected as reference faces for the given character.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterReferencePicturesResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.get_character_reference_pictures(
            id=1,
        )
        """
        _response = self._raw_client.get_character_reference_pictures(id, request_options=request_options)
        return _response.data

    def get_character_by_id(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[CharacterResponse]:
        """
        Returns a single character record by id.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[CharacterResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.get_character_by_id(
            id=1,
        )
        """
        _response = self._raw_client.get_character_by_id(id, request_options=request_options)
        return _response.data

    def delete_character(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterDeleteResponse:
        """
        Deletes a character, clears character assignment from faces, and removes its reference set when present.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.delete_character(
            id=1,
        )
        """
        _response = self._raw_client.delete_character(id, request_options=request_options)
        return _response.data

    def patch_character(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterMutationResponse:
        """
        Updates character fields and clears dependent picture text embeddings when identity data changes.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.patch_character(
            id=1,
        )
        """
        _response = self._raw_client.patch_character(id, request_options=request_options)
        return _response.data

    def get_batch_character_membership(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterMembershipResponse:
        """
        Given a list of picture IDs, returns character_assignments (character_id → [picture_ids]) and pictures_with_faces ([picture_ids]). Used by the AddToCharacter menu to load membership in a single request.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterMembershipResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.get_batch_character_membership()
        """
        _response = self._raw_client.get_batch_character_membership(
            picture_ids=picture_ids, request_options=request_options
        )
        return _response.data

    def get_character_by_project_and_name(
        self, project_name: str, character_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterResponse:
        """
        Returns a character record by name within a named project.

        Parameters
        ----------
        project_name : str

        character_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.get_character_by_project_and_name(
            project_name="example",
            character_name="example",
        )
        """
        _response = self._raw_client.get_character_by_project_and_name(
            project_name, character_name, request_options=request_options
        )
        return _response.data

    def get_character_field_by_id(
        self, id: int, field: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns one character field value, including generated thumbnail handling for field=thumbnail.

        Parameters
        ----------
        id : int

        field : str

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
        client.characters.get_character_field_by_id(
            id=1,
            field="example",
        )
        """
        _response = self._raw_client.get_character_field_by_id(id, field, request_options=request_options)
        return _response.data

    def get_characters(
        self,
        *,
        name: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CharacterListItemResponse]:
        """
        Lists characters, optionally filtered by exact name or project. Pass ``project_id`` as a numeric ID to restrict to one project, or ``UNASSIGNED`` for characters with no project.

        Parameters
        ----------
        name : typing.Optional[str]

        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CharacterListItemResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.get_characters()
        """
        _response = self._raw_client.get_characters(name=name, project_id=project_id, request_options=request_options)
        return _response.data

    def create_character(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterMutationResponse:
        """
        Creates a character and its linked reference picture set.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.create_character(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_character(request=request, request_options=request_options)
        return _response.data

    def assign_face_to_character(
        self,
        character_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterFaceAssignmentResponse:
        """
        Assigns provided face ids or largest faces from picture ids to a character.

        Parameters
        ----------
        character_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterFaceAssignmentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.assign_face_to_character(
            character_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.assign_face_to_character(
            character_id, request=request, request_options=request_options
        )
        return _response.data

    def remove_character_from_faces(
        self,
        character_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterFaceAssignmentResponse:
        """
        Removes character assignment from provided face ids or from faces in provided picture ids.

        Parameters
        ----------
        character_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterFaceAssignmentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.remove_character_from_faces(
            character_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.remove_character_from_faces(
            character_id, request=request, request_options=request_options
        )
        return _response.data

    def search_by_character_likeness(
        self,
        *,
        files: typing.List[core.File],
        top_n: typing.Optional[int] = None,
        pool_m: typing.Optional[int] = None,
        random: typing.Optional[bool] = None,
        threshold: typing.Optional[float] = None,
        combine: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CharacterLikenessResultResponse]:
        """
        Upload one or more images and retrieve vault characters ranked by face similarity (softmax-weighted cosine similarity on InsightFace ArcFace embeddings).

        When multiple query images are provided, per-character scores from each image are combined using the ``combine`` strategy before ranking.

        **Combine modes**
        - `mean` (default): arithmetic mean across query images.
        - `max`: best match to any query image.
        - `min`: must match all query images.
        - `harmonic_mean`: emphasises the worst-matching query.
        - `geometric_mean`: product-like balance.

        **Random modes**
        - `random=false` (default): returns the top `top_n` most similar characters.
        - `random=true`: selects `top_n` characters at random from the `pool_m` most similar candidates.

        Results are ordered by descending similarity score. Only characters with at least one pre-computed face embedding are considered. The most prominent face (largest bounding box) in each uploaded image is used as the query. Images with no detectable face are skipped; returns 422 when no face is detected in any image.

        Parameters
        ----------
        files : typing.List[core.File]
            See core.File for more documentation

        top_n : typing.Optional[int]
            Maximum number of results to return.

        pool_m : typing.Optional[int]
            Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.

        random : typing.Optional[bool]
            When true, return a random sample from the top-M pool.

        threshold : typing.Optional[float]
            Minimum similarity score required to include a result.

        combine : typing.Optional[str]
            How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CharacterLikenessResultResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.characters.search_by_character_likeness()
        """
        _response = self._raw_client.search_by_character_likeness(
            files=files,
            top_n=top_n,
            pool_m=pool_m,
            random=random,
            threshold=threshold,
            combine=combine,
            request_options=request_options,
        )
        return _response.data


class AsyncCharactersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCharactersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCharactersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCharactersClient
        """
        return self._raw_client

    async def get_characters_summary(
        self,
        id: str,
        *,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterSummaryResponse:
        """
        Returns summary counts and thumbnail reference for ALL, UNASSIGNED, SCRAPHEAP, or a specific character id.

        Parameters
        ----------
        id : str

        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterSummaryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.get_characters_summary(
                id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_characters_summary(
            id, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def get_character_reference_pictures(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterReferencePicturesResponse:
        """
        Returns picture ids selected as reference faces for the given character.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterReferencePicturesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.get_character_reference_pictures(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_character_reference_pictures(id, request_options=request_options)
        return _response.data

    async def get_character_by_id(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[CharacterResponse]:
        """
        Returns a single character record by id.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[CharacterResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.get_character_by_id(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_character_by_id(id, request_options=request_options)
        return _response.data

    async def delete_character(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterDeleteResponse:
        """
        Deletes a character, clears character assignment from faces, and removes its reference set when present.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.delete_character(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_character(id, request_options=request_options)
        return _response.data

    async def patch_character(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterMutationResponse:
        """
        Updates character fields and clears dependent picture text embeddings when identity data changes.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.patch_character(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_character(id, request_options=request_options)
        return _response.data

    async def get_batch_character_membership(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterMembershipResponse:
        """
        Given a list of picture IDs, returns character_assignments (character_id → [picture_ids]) and pictures_with_faces ([picture_ids]). Used by the AddToCharacter menu to load membership in a single request.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterMembershipResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.get_batch_character_membership()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_batch_character_membership(
            picture_ids=picture_ids, request_options=request_options
        )
        return _response.data

    async def get_character_by_project_and_name(
        self, project_name: str, character_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterResponse:
        """
        Returns a character record by name within a named project.

        Parameters
        ----------
        project_name : str

        character_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.get_character_by_project_and_name(
                project_name="example",
                character_name="example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_character_by_project_and_name(
            project_name, character_name, request_options=request_options
        )
        return _response.data

    async def get_character_field_by_id(
        self, id: int, field: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns one character field value, including generated thumbnail handling for field=thumbnail.

        Parameters
        ----------
        id : int

        field : str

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
            await client.characters.get_character_field_by_id(
                id=1,
                field="example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_character_field_by_id(id, field, request_options=request_options)
        return _response.data

    async def get_characters(
        self,
        *,
        name: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CharacterListItemResponse]:
        """
        Lists characters, optionally filtered by exact name or project. Pass ``project_id`` as a numeric ID to restrict to one project, or ``UNASSIGNED`` for characters with no project.

        Parameters
        ----------
        name : typing.Optional[str]

        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CharacterListItemResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.get_characters()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_characters(
            name=name, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def create_character(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> CharacterMutationResponse:
        """
        Creates a character and its linked reference picture set.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.create_character(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_character(request=request, request_options=request_options)
        return _response.data

    async def assign_face_to_character(
        self,
        character_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterFaceAssignmentResponse:
        """
        Assigns provided face ids or largest faces from picture ids to a character.

        Parameters
        ----------
        character_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterFaceAssignmentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.assign_face_to_character(
                character_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_face_to_character(
            character_id, request=request, request_options=request_options
        )
        return _response.data

    async def remove_character_from_faces(
        self,
        character_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CharacterFaceAssignmentResponse:
        """
        Removes character assignment from provided face ids or from faces in provided picture ids.

        Parameters
        ----------
        character_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CharacterFaceAssignmentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.remove_character_from_faces(
                character_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_character_from_faces(
            character_id, request=request, request_options=request_options
        )
        return _response.data

    async def search_by_character_likeness(
        self,
        *,
        files: typing.List[core.File],
        top_n: typing.Optional[int] = None,
        pool_m: typing.Optional[int] = None,
        random: typing.Optional[bool] = None,
        threshold: typing.Optional[float] = None,
        combine: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CharacterLikenessResultResponse]:
        """
        Upload one or more images and retrieve vault characters ranked by face similarity (softmax-weighted cosine similarity on InsightFace ArcFace embeddings).

        When multiple query images are provided, per-character scores from each image are combined using the ``combine`` strategy before ranking.

        **Combine modes**
        - `mean` (default): arithmetic mean across query images.
        - `max`: best match to any query image.
        - `min`: must match all query images.
        - `harmonic_mean`: emphasises the worst-matching query.
        - `geometric_mean`: product-like balance.

        **Random modes**
        - `random=false` (default): returns the top `top_n` most similar characters.
        - `random=true`: selects `top_n` characters at random from the `pool_m` most similar candidates.

        Results are ordered by descending similarity score. Only characters with at least one pre-computed face embedding are considered. The most prominent face (largest bounding box) in each uploaded image is used as the query. Images with no detectable face are skipped; returns 422 when no face is detected in any image.

        Parameters
        ----------
        files : typing.List[core.File]
            See core.File for more documentation

        top_n : typing.Optional[int]
            Maximum number of results to return.

        pool_m : typing.Optional[int]
            Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.

        random : typing.Optional[bool]
            When true, return a random sample from the top-M pool.

        threshold : typing.Optional[float]
            Minimum similarity score required to include a result.

        combine : typing.Optional[str]
            How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CharacterLikenessResultResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.characters.search_by_character_likeness()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_by_character_likeness(
            files=files,
            top_n=top_n,
            pool_m=pool_m,
            random=random,
            threshold=threshold,
            combine=combine,
            request_options=request_options,
        )
        return _response.data
