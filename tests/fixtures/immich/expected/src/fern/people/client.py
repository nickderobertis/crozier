

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_face_update_item import AssetFaceUpdateItem
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.people_response_dto import PeopleResponseDto
from ..types.people_update_item import PeopleUpdateItem
from ..types.person_response_dto import PersonResponseDto
from ..types.person_statistics_response_dto import PersonStatisticsResponseDto
from .raw_client import AsyncRawPeopleClient, RawPeopleClient


OMIT = typing.cast(typing.Any, ...)


class PeopleClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPeopleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPeopleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPeopleClient
        """
        return self._raw_client

    def get_all_people(
        self,
        *,
        closest_asset_id: typing.Optional[str] = None,
        closest_person_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        with_hidden: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PeopleResponseDto:
        """
        Retrieve a list of all people.

        Parameters
        ----------
        closest_asset_id : typing.Optional[str]
            Closest asset ID for similarity search

        closest_person_id : typing.Optional[str]
            Closest person ID for similarity search

        page : typing.Optional[int]
            Page number for pagination

        size : typing.Optional[int]
            Number of items per page

        with_hidden : typing.Optional[bool]
            Include hidden people

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PeopleResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.get_all_people()
        """
        _response = self._raw_client.get_all_people(
            closest_asset_id=closest_asset_id,
            closest_person_id=closest_person_id,
            page=page,
            size=size,
            with_hidden=with_hidden,
            request_options=request_options,
        )
        return _response.data

    def create_person(
        self,
        *,
        birth_date: typing.Optional[dt.date] = OMIT,
        color: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersonResponseDto:
        """
        Create a new person that can have multiple faces assigned to them.

        Parameters
        ----------
        birth_date : typing.Optional[dt.date]
            Person date of birth

        color : typing.Optional[str]
            Person color (hex)

        is_favorite : typing.Optional[bool]
            Mark as favorite

        is_hidden : typing.Optional[bool]
            Person visibility (hidden)

        name : typing.Optional[str]
            Person name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.create_person()
        """
        _response = self._raw_client.create_person(
            birth_date=birth_date,
            color=color,
            is_favorite=is_favorite,
            is_hidden=is_hidden,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def update_people(
        self, *, people: typing.Sequence[PeopleUpdateItem], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Bulk update multiple people at once.

        Parameters
        ----------
        people : typing.Sequence[PeopleUpdateItem]
            People to update

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi, PeopleUpdateItem

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.update_people(
            people=[
                PeopleUpdateItem(
                    id="id",
                )
            ],
        )
        """
        _response = self._raw_client.update_people(people=people, request_options=request_options)
        return _response.data

    def delete_people(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Bulk delete a list of people at once.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.delete_people(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_people(ids=ids, request_options=request_options)
        return _response.data

    def merge_people(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Merge an ordered list of people together into a single person. The final name and birth date are always the first defined value, following the order. Also automatically merges people for other users in the cluster group, skipping people that would result in overriding a previously set name or birth date.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Person IDs to merge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.merge_people(
            ids=["ids"],
        )
        """
        _response = self._raw_client.merge_people(ids=ids, request_options=request_options)
        return _response.data

    def get_person(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> PersonResponseDto:
        """
        Retrieve a person by id.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.get_person(
            id="id",
        )
        """
        _response = self._raw_client.get_person(id, request_options=request_options)
        return _response.data

    def update_person(
        self,
        id: str,
        *,
        birth_date: typing.Optional[dt.date] = OMIT,
        color: typing.Optional[str] = OMIT,
        feature_face_asset_id: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersonResponseDto:
        """
        Update an individual person.

        Parameters
        ----------
        id : str

        birth_date : typing.Optional[dt.date]
            Person date of birth

        color : typing.Optional[str]
            Person color (hex)

        feature_face_asset_id : typing.Optional[str]
            Asset ID used for feature face thumbnail

        is_favorite : typing.Optional[bool]
            Mark as favorite

        is_hidden : typing.Optional[bool]
            Person visibility (hidden)

        name : typing.Optional[str]
            Person name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.update_person(
            id="id",
        )
        """
        _response = self._raw_client.update_person(
            id,
            birth_date=birth_date,
            color=color,
            feature_face_asset_id=feature_face_asset_id,
            is_favorite=is_favorite,
            is_hidden=is_hidden,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def delete_person(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an individual person.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.delete_person(
            id="id",
        )
        """
        _response = self._raw_client.delete_person(id, request_options=request_options)
        return _response.data

    def merge_person_legacy(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Merge a list of people into the person specified in the path parameter.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            Person IDs to merge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.merge_person_legacy(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.merge_person_legacy(id, ids=ids, request_options=request_options)
        return _response.data

    def reassign_faces(
        self,
        id: str,
        *,
        data: typing.Sequence[AssetFaceUpdateItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PersonResponseDto]:
        """
        Bulk reassign a list of faces to a different person.

        Parameters
        ----------
        id : str

        data : typing.Sequence[AssetFaceUpdateItem]
            Face update items

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PersonResponseDto]


        Examples
        --------
        from fern import AssetFaceUpdateItem, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.reassign_faces(
            id="id",
            data=[
                AssetFaceUpdateItem(
                    asset_id="assetId",
                    person_id="personId",
                )
            ],
        )
        """
        _response = self._raw_client.reassign_faces(id, data=data, request_options=request_options)
        return _response.data

    def get_person_statistics(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersonStatisticsResponseDto:
        """
        Retrieve statistics about a specific person.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonStatisticsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.people.get_person_statistics(
            id="id",
        )
        """
        _response = self._raw_client.get_person_statistics(id, request_options=request_options)
        return _response.data

    def get_person_thumbnail(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Retrieve the thumbnail file for a person.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.get_person_thumbnail(id, request_options=request_options) as r:
            yield from r.data


class AsyncPeopleClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPeopleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPeopleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPeopleClient
        """
        return self._raw_client

    async def get_all_people(
        self,
        *,
        closest_asset_id: typing.Optional[str] = None,
        closest_person_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        with_hidden: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PeopleResponseDto:
        """
        Retrieve a list of all people.

        Parameters
        ----------
        closest_asset_id : typing.Optional[str]
            Closest asset ID for similarity search

        closest_person_id : typing.Optional[str]
            Closest person ID for similarity search

        page : typing.Optional[int]
            Page number for pagination

        size : typing.Optional[int]
            Number of items per page

        with_hidden : typing.Optional[bool]
            Include hidden people

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PeopleResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.get_all_people()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_people(
            closest_asset_id=closest_asset_id,
            closest_person_id=closest_person_id,
            page=page,
            size=size,
            with_hidden=with_hidden,
            request_options=request_options,
        )
        return _response.data

    async def create_person(
        self,
        *,
        birth_date: typing.Optional[dt.date] = OMIT,
        color: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersonResponseDto:
        """
        Create a new person that can have multiple faces assigned to them.

        Parameters
        ----------
        birth_date : typing.Optional[dt.date]
            Person date of birth

        color : typing.Optional[str]
            Person color (hex)

        is_favorite : typing.Optional[bool]
            Mark as favorite

        is_hidden : typing.Optional[bool]
            Person visibility (hidden)

        name : typing.Optional[str]
            Person name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.create_person()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_person(
            birth_date=birth_date,
            color=color,
            is_favorite=is_favorite,
            is_hidden=is_hidden,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def update_people(
        self, *, people: typing.Sequence[PeopleUpdateItem], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Bulk update multiple people at once.

        Parameters
        ----------
        people : typing.Sequence[PeopleUpdateItem]
            People to update

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PeopleUpdateItem

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.update_people(
                people=[
                    PeopleUpdateItem(
                        id="id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_people(people=people, request_options=request_options)
        return _response.data

    async def delete_people(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Bulk delete a list of people at once.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.delete_people(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_people(ids=ids, request_options=request_options)
        return _response.data

    async def merge_people(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Merge an ordered list of people together into a single person. The final name and birth date are always the first defined value, following the order. Also automatically merges people for other users in the cluster group, skipping people that would result in overriding a previously set name or birth date.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Person IDs to merge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.merge_people(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.merge_people(ids=ids, request_options=request_options)
        return _response.data

    async def get_person(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersonResponseDto:
        """
        Retrieve a person by id.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.get_person(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_person(id, request_options=request_options)
        return _response.data

    async def update_person(
        self,
        id: str,
        *,
        birth_date: typing.Optional[dt.date] = OMIT,
        color: typing.Optional[str] = OMIT,
        feature_face_asset_id: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersonResponseDto:
        """
        Update an individual person.

        Parameters
        ----------
        id : str

        birth_date : typing.Optional[dt.date]
            Person date of birth

        color : typing.Optional[str]
            Person color (hex)

        feature_face_asset_id : typing.Optional[str]
            Asset ID used for feature face thumbnail

        is_favorite : typing.Optional[bool]
            Mark as favorite

        is_hidden : typing.Optional[bool]
            Person visibility (hidden)

        name : typing.Optional[str]
            Person name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.update_person(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_person(
            id,
            birth_date=birth_date,
            color=color,
            feature_face_asset_id=feature_face_asset_id,
            is_favorite=is_favorite,
            is_hidden=is_hidden,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def delete_person(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an individual person.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.delete_person(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_person(id, request_options=request_options)
        return _response.data

    async def merge_person_legacy(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Merge a list of people into the person specified in the path parameter.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            Person IDs to merge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.merge_person_legacy(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.merge_person_legacy(id, ids=ids, request_options=request_options)
        return _response.data

    async def reassign_faces(
        self,
        id: str,
        *,
        data: typing.Sequence[AssetFaceUpdateItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PersonResponseDto]:
        """
        Bulk reassign a list of faces to a different person.

        Parameters
        ----------
        id : str

        data : typing.Sequence[AssetFaceUpdateItem]
            Face update items

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PersonResponseDto]


        Examples
        --------
        import asyncio

        from fern import AssetFaceUpdateItem, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.reassign_faces(
                id="id",
                data=[
                    AssetFaceUpdateItem(
                        asset_id="assetId",
                        person_id="personId",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reassign_faces(id, data=data, request_options=request_options)
        return _response.data

    async def get_person_statistics(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersonStatisticsResponseDto:
        """
        Retrieve statistics about a specific person.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonStatisticsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.people.get_person_statistics(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_person_statistics(id, request_options=request_options)
        return _response.data

    async def get_person_thumbnail(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Retrieve the thumbnail file for a person.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.get_person_thumbnail(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
