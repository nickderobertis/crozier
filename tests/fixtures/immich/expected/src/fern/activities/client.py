

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.activity_response_dto import ActivityResponseDto
from ..types.activity_statistics_response_dto import ActivityStatisticsResponseDto
from ..types.reaction_level import ReactionLevel
from ..types.reaction_type import ReactionType
from .raw_client import AsyncRawActivitiesClient, RawActivitiesClient


OMIT = typing.cast(typing.Any, ...)


class ActivitiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActivitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActivitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActivitiesClient
        """
        return self._raw_client

    def get_activities(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        level: typing.Optional[ReactionLevel] = None,
        type: typing.Optional[ReactionType] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ActivityResponseDto]:
        """
        Returns a list of activities for the selected asset or album. The activities are returned in sorted order, with the oldest activities appearing first.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        level : typing.Optional[ReactionLevel]

        type : typing.Optional[ReactionType]

        user_id : typing.Optional[str]
            Filter by user ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ActivityResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.activities.get_activities(
            album_id="albumId",
        )
        """
        _response = self._raw_client.get_activities(
            album_id=album_id,
            asset_id=asset_id,
            level=level,
            type=type,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    def create_activity(
        self,
        *,
        album_id: str,
        type: ReactionType,
        asset_id: typing.Optional[str] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityResponseDto:
        """
        Create a like or a comment for an album, or an asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        type : ReactionType

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        comment : typing.Optional[str]
            Comment text (required if type is comment)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityResponseDto


        Examples
        --------
        from fern import FernApi, ReactionType

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.activities.create_activity(
            album_id="albumId",
            type=ReactionType.COMMENT,
        )
        """
        _response = self._raw_client.create_activity(
            album_id=album_id, type=type, asset_id=asset_id, comment=comment, request_options=request_options
        )
        return _response.data

    def get_activity_statistics(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityStatisticsResponseDto:
        """
        Returns the number of likes and comments for a given album or asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityStatisticsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.activities.get_activity_statistics(
            album_id="albumId",
        )
        """
        _response = self._raw_client.get_activity_statistics(
            album_id=album_id, asset_id=asset_id, request_options=request_options
        )
        return _response.data

    def delete_activity(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes a like or comment from a given album or asset in an album.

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
        client.activities.delete_activity(
            id="id",
        )
        """
        _response = self._raw_client.delete_activity(id, request_options=request_options)
        return _response.data


class AsyncActivitiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActivitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActivitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActivitiesClient
        """
        return self._raw_client

    async def get_activities(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        level: typing.Optional[ReactionLevel] = None,
        type: typing.Optional[ReactionType] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ActivityResponseDto]:
        """
        Returns a list of activities for the selected asset or album. The activities are returned in sorted order, with the oldest activities appearing first.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        level : typing.Optional[ReactionLevel]

        type : typing.Optional[ReactionType]

        user_id : typing.Optional[str]
            Filter by user ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ActivityResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.activities.get_activities(
                album_id="albumId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_activities(
            album_id=album_id,
            asset_id=asset_id,
            level=level,
            type=type,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    async def create_activity(
        self,
        *,
        album_id: str,
        type: ReactionType,
        asset_id: typing.Optional[str] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityResponseDto:
        """
        Create a like or a comment for an album, or an asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        type : ReactionType

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        comment : typing.Optional[str]
            Comment text (required if type is comment)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ReactionType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.activities.create_activity(
                album_id="albumId",
                type=ReactionType.COMMENT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_activity(
            album_id=album_id, type=type, asset_id=asset_id, comment=comment, request_options=request_options
        )
        return _response.data

    async def get_activity_statistics(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityStatisticsResponseDto:
        """
        Returns the number of likes and comments for a given album or asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityStatisticsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.activities.get_activity_statistics(
                album_id="albumId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_activity_statistics(
            album_id=album_id, asset_id=asset_id, request_options=request_options
        )
        return _response.data

    async def delete_activity(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes a like or comment from a given album or asset in an album.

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
            await client.activities.delete_activity(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_activity(id, request_options=request_options)
        return _response.data
