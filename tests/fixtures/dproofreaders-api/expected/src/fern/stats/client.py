

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project_stats import ProjectStats
from ..types.site_round_stats import SiteRoundStats
from ..types.site_stats import SiteStats
from ..types.user_round_stats import UserRoundStats
from .raw_client import AsyncRawStatsClient, RawStatsClient


class StatsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatsClient
        """
        return self._raw_client

    def get_stats_site(self, *, request_options: typing.Optional[RequestOptions] = None) -> SiteStats:
        """
        Get site statistics

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteStats
            Site statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_site()
        """
        _response = self._raw_client.get_stats_site(request_options=request_options)
        return _response.data

    def get_stats_site_projects_stages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, ProjectStats]:
        """
        Gets site statistics for the number of projects in all stages

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, ProjectStats]
            Requested project statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_site_projects_stages()
        """
        _response = self._raw_client.get_stats_site_projects_stages(request_options=request_options)
        return _response.data

    def get_stats_site_projects_states(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, ProjectStats]:
        """
        Gets site statistics for the number of projects in all states

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, ProjectStats]
            Requested project statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_site_projects_states()
        """
        _response = self._raw_client.get_stats_site_projects_states(request_options=request_options)
        return _response.data

    def get_stats_site_rounds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, SiteRoundStats]:
        """
        Gets the site statistics for all rounds

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, SiteRoundStats]
            Requested round statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_site_rounds()
        """
        _response = self._raw_client.get_stats_site_rounds(request_options=request_options)
        return _response.data

    def get_stats_site_rounds_roundid(
        self, roundid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SiteRoundStats:
        """
        Gets the site statistics for a round

        Parameters
        ----------
        roundid : str
            Round ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteRoundStats
            Requested round statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_site_rounds_roundid(
            roundid="roundid",
        )
        """
        _response = self._raw_client.get_stats_site_rounds_roundid(roundid, request_options=request_options)
        return _response.data

    def get_stats_user_username_rounds(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, UserRoundStats]:
        """
        Gets the user statistics for all rounds

        Parameters
        ----------
        username : str
            Username

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, UserRoundStats]
            Requested round statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_user_username_rounds(
            username="username",
        )
        """
        _response = self._raw_client.get_stats_user_username_rounds(username, request_options=request_options)
        return _response.data

    def get_stats_user_username_rounds_roundid(
        self, username: str, roundid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserRoundStats:
        """
        Gets the user statistics for a round

        Parameters
        ----------
        username : str
            Username

        roundid : str
            Round ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoundStats
            Requested round statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats_user_username_rounds_roundid(
            username="username",
            roundid="roundid",
        )
        """
        _response = self._raw_client.get_stats_user_username_rounds_roundid(
            username, roundid, request_options=request_options
        )
        return _response.data


class AsyncStatsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatsClient
        """
        return self._raw_client

    async def get_stats_site(self, *, request_options: typing.Optional[RequestOptions] = None) -> SiteStats:
        """
        Get site statistics

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteStats
            Site statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_site()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_site(request_options=request_options)
        return _response.data

    async def get_stats_site_projects_stages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, ProjectStats]:
        """
        Gets site statistics for the number of projects in all stages

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, ProjectStats]
            Requested project statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_site_projects_stages()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_site_projects_stages(request_options=request_options)
        return _response.data

    async def get_stats_site_projects_states(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, ProjectStats]:
        """
        Gets site statistics for the number of projects in all states

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, ProjectStats]
            Requested project statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_site_projects_states()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_site_projects_states(request_options=request_options)
        return _response.data

    async def get_stats_site_rounds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, SiteRoundStats]:
        """
        Gets the site statistics for all rounds

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, SiteRoundStats]
            Requested round statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_site_rounds()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_site_rounds(request_options=request_options)
        return _response.data

    async def get_stats_site_rounds_roundid(
        self, roundid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SiteRoundStats:
        """
        Gets the site statistics for a round

        Parameters
        ----------
        roundid : str
            Round ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteRoundStats
            Requested round statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_site_rounds_roundid(
                roundid="roundid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_site_rounds_roundid(roundid, request_options=request_options)
        return _response.data

    async def get_stats_user_username_rounds(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, UserRoundStats]:
        """
        Gets the user statistics for all rounds

        Parameters
        ----------
        username : str
            Username

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, UserRoundStats]
            Requested round statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_user_username_rounds(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_user_username_rounds(username, request_options=request_options)
        return _response.data

    async def get_stats_user_username_rounds_roundid(
        self, username: str, roundid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserRoundStats:
        """
        Gets the user statistics for a round

        Parameters
        ----------
        username : str
            Username

        roundid : str
            Round ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoundStats
            Requested round statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats_user_username_rounds_roundid(
                username="username",
                roundid="roundid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_user_username_rounds_roundid(
            username, roundid, request_options=request_options
        )
        return _response.data
