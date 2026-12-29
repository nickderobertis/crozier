

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.component import Component
from ..types.notification_settings_out import NotificationSettingsOut
from ..types.profile_out import ProfileOut
from ..types.saved_view_out import SavedViewOut
from ..types.stats_out import StatsOut
from .raw_client import AsyncRawProfileClient, RawProfileClient


OMIT = typing.cast(typing.Any, ...)


class ProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileClient
        """
        return self._raw_client

    def get_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileOut:
        """
        This user's preferences. Empty defaults when they have not answered yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.get_profile()
        """
        _response = self._raw_client.get_profile(request_options=request_options)
        return _response.data

    def put_profile(
        self,
        *,
        persona: typing.Optional[str] = OMIT,
        banks: typing.Optional[typing.Sequence[str]] = OMIT,
        families: typing.Optional[typing.Sequence[str]] = OMIT,
        typical_amount: typing.Optional[float] = OMIT,
        typical_term_months: typing.Optional[int] = OMIT,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileOut:
        """
        Write the profile. A partial body updates only the fields it carries.

        PUT rather than PATCH is a small lie about semantics, and a deliberate one:
        the interview arrives in pieces as the agent asks questions, and requiring
        the client to send the whole profile every time would mean a dropped answer
        silently erases an earlier one.

        Parameters
        ----------
        persona : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]

        families : typing.Optional[typing.Sequence[str]]

        typical_amount : typing.Optional[float]

        typical_term_months : typing.Optional[int]

        answers : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.put_profile()
        """
        _response = self._raw_client.put_profile(
            persona=persona,
            banks=banks,
            families=families,
            typical_amount=typical_amount,
            typical_term_months=typical_term_months,
            answers=answers,
            request_options=request_options,
        )
        return _response.data

    def get_notification_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationSettingsOut:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationSettingsOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.get_notification_settings()
        """
        _response = self._raw_client.get_notification_settings(request_options=request_options)
        return _response.data

    def put_notification_settings(
        self,
        *,
        notification_email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationSettingsOut:
        """
        Parameters
        ----------
        notification_email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationSettingsOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.put_notification_settings()
        """
        _response = self._raw_client.put_notification_settings(
            notification_email=notification_email, request_options=request_options
        )
        return _response.data

    def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsOut:
        """
        This user's own usage, for the profile overview.

        Eight counts and two timestamps, all from tables that already exist. Written
        as separate queries rather than one join with conditional aggregates: they hit
        four unrelated tables, each count is an index-only scan, and a single clever
        statement here would be harder to read than the page it feeds.

        Message counts go through the session join rather than a `user_id` on
        `chat_messages`, because there is no such column -- a message belongs to a
        conversation, and the conversation belongs to the user. That is the right
        shape; it just means these two counts are the only ones with a subquery.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.get_stats()
        """
        _response = self._raw_client.get_stats(request_options=request_options)
        return _response.data

    def list_views(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SavedViewOut]:
        """
        Every dashboard this user kept, newest first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SavedViewOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.list_views()
        """
        _response = self._raw_client.list_views(request_options=request_options)
        return _response.data

    def put_view(
        self,
        slug_path_param: str,
        *,
        slug: str,
        title: str,
        components: typing.Optional[typing.Sequence[Component]] = OMIT,
        generated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedViewOut:
        """
        Create or replace a saved dashboard.

        Component types are not checked against a catalog here. The catalog lives in
        the frontend, and duplicating it in Python would guarantee the two drift;
        an unknown type renders as a visible placeholder tile instead -- which
        matters, because the AI Overview page writes this JSON and a model will
        eventually name a component that does not exist.

        Parameters
        ----------
        slug_path_param : str

        slug : str

        title : str

        components : typing.Optional[typing.Sequence[Component]]

        generated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedViewOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.put_view(
            slug_path_param="slug",
            slug="slug",
            title="title",
        )
        """
        _response = self._raw_client.put_view(
            slug_path_param,
            slug=slug,
            title=title,
            components=components,
            generated=generated,
            request_options=request_options,
        )
        return _response.data

    def delete_view(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        slug : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.profile.delete_view(
            slug="slug",
        )
        """
        _response = self._raw_client.delete_view(slug, request_options=request_options)
        return _response.data


class AsyncProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileClient
        """
        return self._raw_client

    async def get_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileOut:
        """
        This user's preferences. Empty defaults when they have not answered yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.get_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_profile(request_options=request_options)
        return _response.data

    async def put_profile(
        self,
        *,
        persona: typing.Optional[str] = OMIT,
        banks: typing.Optional[typing.Sequence[str]] = OMIT,
        families: typing.Optional[typing.Sequence[str]] = OMIT,
        typical_amount: typing.Optional[float] = OMIT,
        typical_term_months: typing.Optional[int] = OMIT,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileOut:
        """
        Write the profile. A partial body updates only the fields it carries.

        PUT rather than PATCH is a small lie about semantics, and a deliberate one:
        the interview arrives in pieces as the agent asks questions, and requiring
        the client to send the whole profile every time would mean a dropped answer
        silently erases an earlier one.

        Parameters
        ----------
        persona : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]

        families : typing.Optional[typing.Sequence[str]]

        typical_amount : typing.Optional[float]

        typical_term_months : typing.Optional[int]

        answers : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.put_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_profile(
            persona=persona,
            banks=banks,
            families=families,
            typical_amount=typical_amount,
            typical_term_months=typical_term_months,
            answers=answers,
            request_options=request_options,
        )
        return _response.data

    async def get_notification_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationSettingsOut:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationSettingsOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.get_notification_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_notification_settings(request_options=request_options)
        return _response.data

    async def put_notification_settings(
        self,
        *,
        notification_email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationSettingsOut:
        """
        Parameters
        ----------
        notification_email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationSettingsOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.put_notification_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_notification_settings(
            notification_email=notification_email, request_options=request_options
        )
        return _response.data

    async def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsOut:
        """
        This user's own usage, for the profile overview.

        Eight counts and two timestamps, all from tables that already exist. Written
        as separate queries rather than one join with conditional aggregates: they hit
        four unrelated tables, each count is an index-only scan, and a single clever
        statement here would be harder to read than the page it feeds.

        Message counts go through the session join rather than a `user_id` on
        `chat_messages`, because there is no such column -- a message belongs to a
        conversation, and the conversation belongs to the user. That is the right
        shape; it just means these two counts are the only ones with a subquery.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.get_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats(request_options=request_options)
        return _response.data

    async def list_views(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SavedViewOut]:
        """
        Every dashboard this user kept, newest first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SavedViewOut]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.list_views()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_views(request_options=request_options)
        return _response.data

    async def put_view(
        self,
        slug_path_param: str,
        *,
        slug: str,
        title: str,
        components: typing.Optional[typing.Sequence[Component]] = OMIT,
        generated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedViewOut:
        """
        Create or replace a saved dashboard.

        Component types are not checked against a catalog here. The catalog lives in
        the frontend, and duplicating it in Python would guarantee the two drift;
        an unknown type renders as a visible placeholder tile instead -- which
        matters, because the AI Overview page writes this JSON and a model will
        eventually name a component that does not exist.

        Parameters
        ----------
        slug_path_param : str

        slug : str

        title : str

        components : typing.Optional[typing.Sequence[Component]]

        generated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedViewOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.put_view(
                slug_path_param="slug",
                slug="slug",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_view(
            slug_path_param,
            slug=slug,
            title=title,
            components=components,
            generated=generated,
            request_options=request_options,
        )
        return _response.data

    async def delete_view(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        slug : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.profile.delete_view(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_view(slug, request_options=request_options)
        return _response.data
