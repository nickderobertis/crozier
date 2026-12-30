

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.iq_pong import IqPong
from ..types.iq_result_version import IqResultVersion
from ..types.stanza import Stanza
from ..types.to import To
from .raw_client import AsyncRawQueryClient, RawQueryClient
from .types.get_rest_upload_request_to_response import GetRestUploadRequestToResponse


class QueryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQueryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQueryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQueryClient
        """
        return self._raw_client

    def ping_a_local_or_remote_server_or_other_entity(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IqPong:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IqPong
            Test reachability of some address

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.ping_a_local_or_remote_server_or_other_entity(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.ping_a_local_or_remote_server_or_other_entity(to, request_options=request_options)
        return _response.data

    def ask_what_software_version_is_used(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IqResultVersion:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IqResultVersion
            Version query response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.ask_what_software_version_is_used(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.ask_what_software_version_is_used(to, request_options=request_options)
        return _response.data

    def query_a_remote_entity_for_supported_features(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.query_a_remote_entity_for_supported_features(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.query_a_remote_entity_for_supported_features(to, request_options=request_options)
        return _response.data

    def query_an_entity_for_related_services_chat_rooms_or_other_items(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.query_an_entity_for_related_services_chat_rooms_or_other_items(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.query_an_entity_for_related_services_chat_rooms_or_other_items(
            to, request_options=request_options
        )
        return _response.data

    def query_for_external_services_usually_stun_and_turn(
        self, to: To, *, type: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.query_for_external_services_usually_stun_and_turn(
            to="alice@example.com",
            type="stun",
        )
        """
        _response = self._raw_client.query_for_external_services_usually_stun_and_turn(
            to, type=type, request_options=request_options
        )
        return _response.data

    def query_a_message_archive(
        self,
        to: To,
        *,
        with_: typing.Optional[str] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        after_id: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        max: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        with_ : typing.Optional[str]

        start : typing.Optional[str]

        end : typing.Optional[str]

        before_id : typing.Optional[str]

        after_id : typing.Optional[str]

        ids : typing.Optional[str]
            comma-separated list of archive ids

        after : typing.Optional[str]

        before : typing.Optional[str]

        max : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.query_a_message_archive(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.query_a_message_archive(
            to,
            with_=with_,
            start=start,
            end=end,
            before_id=before_id,
            after_id=after_id,
            ids=ids,
            after=after,
            before=before,
            max=max,
            request_options=request_options,
        )
        return _response.data

    def query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
            to, request_options=request_options
        )
        return _response.data

    def query_an_entity_for_statistics(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.query_an_entity_for_statistics(
            to="alice@example.com",
        )
        """
        _response = self._raw_client.query_an_entity_for_statistics(to, request_options=request_options)
        return _response.data

    def request_space_for_uploading_a_file_to_the_server(
        self,
        to: To,
        *,
        filename: str,
        size: int,
        content_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRestUploadRequestToResponse:
        """
        Parameters
        ----------
        to : To

        filename : str

        size : int

        content_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRestUploadRequestToResponse
            Successful slot request.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.query.request_space_for_uploading_a_file_to_the_server(
            to="alice@example.com",
            filename="filename",
            size=1,
        )
        """
        _response = self._raw_client.request_space_for_uploading_a_file_to_the_server(
            to, filename=filename, size=size, content_type=content_type, request_options=request_options
        )
        return _response.data


class AsyncQueryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQueryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQueryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQueryClient
        """
        return self._raw_client

    async def ping_a_local_or_remote_server_or_other_entity(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IqPong:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IqPong
            Test reachability of some address

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.ping_a_local_or_remote_server_or_other_entity(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ping_a_local_or_remote_server_or_other_entity(
            to, request_options=request_options
        )
        return _response.data

    async def ask_what_software_version_is_used(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IqResultVersion:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IqResultVersion
            Version query response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.ask_what_software_version_is_used(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ask_what_software_version_is_used(to, request_options=request_options)
        return _response.data

    async def query_a_remote_entity_for_supported_features(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.query_a_remote_entity_for_supported_features(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_remote_entity_for_supported_features(
            to, request_options=request_options
        )
        return _response.data

    async def query_an_entity_for_related_services_chat_rooms_or_other_items(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.query_an_entity_for_related_services_chat_rooms_or_other_items(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_entity_for_related_services_chat_rooms_or_other_items(
            to, request_options=request_options
        )
        return _response.data

    async def query_for_external_services_usually_stun_and_turn(
        self, to: To, *, type: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.query_for_external_services_usually_stun_and_turn(
                to="alice@example.com",
                type="stun",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_for_external_services_usually_stun_and_turn(
            to, type=type, request_options=request_options
        )
        return _response.data

    async def query_a_message_archive(
        self,
        to: To,
        *,
        with_: typing.Optional[str] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        after_id: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        max: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        with_ : typing.Optional[str]

        start : typing.Optional[str]

        end : typing.Optional[str]

        before_id : typing.Optional[str]

        after_id : typing.Optional[str]

        ids : typing.Optional[str]
            comma-separated list of archive ids

        after : typing.Optional[str]

        before : typing.Optional[str]

        max : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.query_a_message_archive(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_message_archive(
            to,
            with_=with_,
            start=start,
            end=end,
            before_id=before_id,
            after_id=after_id,
            ids=ids,
            after=after,
            before=before,
            max=max,
            request_options=request_options,
        )
        return _response.data

    async def query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
            to, request_options=request_options
        )
        return _response.data

    async def query_an_entity_for_statistics(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.query_an_entity_for_statistics(
                to="alice@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_entity_for_statistics(to, request_options=request_options)
        return _response.data

    async def request_space_for_uploading_a_file_to_the_server(
        self,
        to: To,
        *,
        filename: str,
        size: int,
        content_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRestUploadRequestToResponse:
        """
        Parameters
        ----------
        to : To

        filename : str

        size : int

        content_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRestUploadRequestToResponse
            Successful slot request.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.query.request_space_for_uploading_a_file_to_the_server(
                to="alice@example.com",
                filename="filename",
                size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_space_for_uploading_a_file_to_the_server(
            to, filename=filename, size=size, content_type=content_type, request_options=request_options
        )
        return _response.data
