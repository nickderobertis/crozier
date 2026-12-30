

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.share import Share
from .raw_client import AsyncRawSharesClient, RawSharesClient
from .types.list_shares_response import ListSharesResponse
from .types.update_share_request_up_to import UpdateShareRequestUpTo


OMIT = typing.cast(typing.Any, ...)


class SharesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharesClient
        """
        return self._raw_client

    def list_shares(
        self,
        *,
        session_id: typing.Optional[str] = None,
        all_: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSharesResponse:
        """
        The caller's links in the context the token names, newest first, each with its link, the session's title at the last event the link shows, the session's last event now, and its state. A link is `suspended` while its read is refused, with `reason`: `sharing_off` while the context does not allow sharing, `audience_narrowed` while its setting no longer admits the link's audience, `session_unreachable` when the session was deleted. A suspended link works again once the reason is gone; delete it to stop it for good. An organization's owner or admin reads every link of the organization's sessions with `all=true`. A key's token lists the links of the sessions its grants cover `topos:session.read` on, and no others.

        Parameters
        ----------
        session_id : typing.Optional[str]
            The links of one session alone.

        all_ : typing.Optional[bool]
            `true` lists every link of the organization's sessions, for its owners and admins.

        limit : typing.Optional[int]
            The most links a page holds, 50 when absent.

        cursor : typing.Optional[str]
            The `next_cursor` of the page before.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSharesResponse
            A page of links.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.shares.list_shares()
        """
        _response = self._raw_client.list_shares(
            session_id=session_id, all_=all_, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def create_share(self, *, session_id: str, request_options: typing.Optional[RequestOptions] = None) -> Share:
        """
        Makes a read-only link to a session the caller started, in the context the token names, up to its last finished turn: the session's last event while it is idle or ended, and the turn before while it runs. Anyone holding the link reads that part of the conversation, signed out, and never what follows; moving the link to a later turn is an update. A reader sees the messages, the answers, a summary of each step, the pictures an answer showed and the files it linked, each of which the reader can download, and never the person's own images or files, a command or its output, the contents of any other file or the sharer's name. A person's context always shares; an organization's shares once its owners and admins turn sharing on. A person makes at most 30 links an hour and holds at most 1,000. A key's token shares a session its grants cover `topos:session.read` on. The body names `session_id` and nothing else.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Share
            The share, with its link.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.shares.create_share(
            session_id="ses_01M34G2JF01B91B8399CD1G6YP",
        )
        """
        _response = self._raw_client.create_share(session_id=session_id, request_options=request_options)
        return _response.data

    def delete_share(self, share_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the link, so it stops working for everyone at once. Its creator deletes it, and an organization's owner or admin deletes any link of the organization's sessions. Deleting a link that is not there is no error.

        Parameters
        ----------
        share_id : str
            A link's id, `shr_` and 26 characters, as the create and the list answer it.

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
        client.shares.delete_share(
            share_id="share_id",
        )
        """
        _response = self._raw_client.delete_share(share_id, request_options=request_options)
        return _response.data

    def update_share(
        self, share_id: str, *, up_to: UpdateShareRequestUpTo, request_options: typing.Optional[RequestOptions] = None
    ) -> Share:
        """
        Moves the link to the session's last finished turn now, so its readers see what followed. The link itself does not change. Only its creator moves it, while it is not suspended. The body is `{"up_to": "latest"}`.

        Parameters
        ----------
        share_id : str
            A link's id, `shr_` and 26 characters, as the create and the list answer it.

        up_to : UpdateShareRequestUpTo

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Share
            The share at its new bound.

        Examples
        --------
        from fern.shares import UpdateShareRequestUpTo

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.shares.update_share(
            share_id="share_id",
            up_to=UpdateShareRequestUpTo.LATEST,
        )
        """
        _response = self._raw_client.update_share(share_id, up_to=up_to, request_options=request_options)
        return _response.data


class AsyncSharesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharesClient
        """
        return self._raw_client

    async def list_shares(
        self,
        *,
        session_id: typing.Optional[str] = None,
        all_: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSharesResponse:
        """
        The caller's links in the context the token names, newest first, each with its link, the session's title at the last event the link shows, the session's last event now, and its state. A link is `suspended` while its read is refused, with `reason`: `sharing_off` while the context does not allow sharing, `audience_narrowed` while its setting no longer admits the link's audience, `session_unreachable` when the session was deleted. A suspended link works again once the reason is gone; delete it to stop it for good. An organization's owner or admin reads every link of the organization's sessions with `all=true`. A key's token lists the links of the sessions its grants cover `topos:session.read` on, and no others.

        Parameters
        ----------
        session_id : typing.Optional[str]
            The links of one session alone.

        all_ : typing.Optional[bool]
            `true` lists every link of the organization's sessions, for its owners and admins.

        limit : typing.Optional[int]
            The most links a page holds, 50 when absent.

        cursor : typing.Optional[str]
            The `next_cursor` of the page before.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSharesResponse
            A page of links.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shares.list_shares()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_shares(
            session_id=session_id, all_=all_, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def create_share(self, *, session_id: str, request_options: typing.Optional[RequestOptions] = None) -> Share:
        """
        Makes a read-only link to a session the caller started, in the context the token names, up to its last finished turn: the session's last event while it is idle or ended, and the turn before while it runs. Anyone holding the link reads that part of the conversation, signed out, and never what follows; moving the link to a later turn is an update. A reader sees the messages, the answers, a summary of each step, the pictures an answer showed and the files it linked, each of which the reader can download, and never the person's own images or files, a command or its output, the contents of any other file or the sharer's name. A person's context always shares; an organization's shares once its owners and admins turn sharing on. A person makes at most 30 links an hour and holds at most 1,000. A key's token shares a session its grants cover `topos:session.read` on. The body names `session_id` and nothing else.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Share
            The share, with its link.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shares.create_share(
                session_id="ses_01M34G2JF01B91B8399CD1G6YP",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_share(session_id=session_id, request_options=request_options)
        return _response.data

    async def delete_share(self, share_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the link, so it stops working for everyone at once. Its creator deletes it, and an organization's owner or admin deletes any link of the organization's sessions. Deleting a link that is not there is no error.

        Parameters
        ----------
        share_id : str
            A link's id, `shr_` and 26 characters, as the create and the list answer it.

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
            await client.shares.delete_share(
                share_id="share_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_share(share_id, request_options=request_options)
        return _response.data

    async def update_share(
        self, share_id: str, *, up_to: UpdateShareRequestUpTo, request_options: typing.Optional[RequestOptions] = None
    ) -> Share:
        """
        Moves the link to the session's last finished turn now, so its readers see what followed. The link itself does not change. Only its creator moves it, while it is not suspended. The body is `{"up_to": "latest"}`.

        Parameters
        ----------
        share_id : str
            A link's id, `shr_` and 26 characters, as the create and the list answer it.

        up_to : UpdateShareRequestUpTo

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Share
            The share at its new bound.

        Examples
        --------
        import asyncio

        from fern.shares import UpdateShareRequestUpTo

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shares.update_share(
                share_id="share_id",
                up_to=UpdateShareRequestUpTo.LATEST,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_share(share_id, up_to=up_to, request_options=request_options)
        return _response.data
