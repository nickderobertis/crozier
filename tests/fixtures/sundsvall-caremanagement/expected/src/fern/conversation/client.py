

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_message import CreateMessage
from ..types.message import Message
from ..types.unread_count import UnreadCount
from .raw_client import AsyncRawConversationClient, RawConversationClient


OMIT = typing.cast(typing.Any, ...)


class ConversationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConversationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConversationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConversationClient
        """
        return self._raw_client

    def list1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Message]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Message]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.conversation.list1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list1(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    def create_message(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        message: CreateMessage,
        attachments: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Multipart request. The 'message' part carries the message (JSON) including the sender ('direction' and 'author'); the optional 'attachments' part carries the files to attach (any type).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message : CreateMessage

        attachments : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CreateMessage, CreateMessageDirection, FernApi

        client = FernApi()
        client.conversation.create_message(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            message=CreateMessage(
                direction=CreateMessageDirection.INBOUND,
                body="Please complete your application with a valid certificate.",
            ),
        )
        """
        _response = self._raw_client.create_message(
            municipality_id,
            namespace,
            errand_id,
            message=message,
            attachments=attachments,
            request_options=request_options,
        )
        return _response.data

    def mark_read(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sent_by: str,
        message_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Marks the given messages as read for the caller's side (derived from the 'X-Sent-By' header). Idempotent, and not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        sent_by : str
            Caller identity (type=adAccount → caseworker, type=partyId → applicant)

        message_ids : typing.Sequence[str]
            Ids of the read messages. Must reference messages on the same errand.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.conversation.mark_read(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            sent_by="joe001doe; type=adAccount",
            message_ids=["f47ac10b-58cc-4372-a567-0e02b2c3d479"],
        )
        """
        _response = self._raw_client.mark_read(
            municipality_id,
            namespace,
            errand_id,
            sent_by=sent_by,
            message_ids=message_ids,
            request_options=request_options,
        )
        return _response.data

    def read3(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        message_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Message:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.conversation.read3(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            message_id="messageId",
        )
        """
        _response = self._raw_client.read3(
            municipality_id, namespace, errand_id, message_id, request_options=request_options
        )
        return _response.data

    def stream_attachment_file(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        message_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Streams the attachment file content

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message_id : str

        attachment_id : str
            Attachment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.conversation.stream_attachment_file(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            message_id="messageId",
            attachment_id="attachmentId",
        )
        """
        _response = self._raw_client.stream_attachment_file(
            municipality_id, namespace, errand_id, message_id, attachment_id, request_options=request_options
        )
        return _response.data

    def unread_count(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sent_by: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnreadCount:
        """
        Returns how many messages addressed to the caller are unread. The caller's side is derived from the 'X-Sent-By' header (type=adAccount → caseworker, type=partyId → applicant). A read-only poll that is not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        sent_by : str
            Caller identity (type=adAccount → caseworker, type=partyId → applicant)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnreadCount
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.conversation.unread_count(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            sent_by="joe001doe; type=adAccount",
        )
        """
        _response = self._raw_client.unread_count(
            municipality_id, namespace, errand_id, sent_by=sent_by, request_options=request_options
        )
        return _response.data


class AsyncConversationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConversationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConversationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConversationClient
        """
        return self._raw_client

    async def list1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Message]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Message]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.conversation.list1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list1(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    async def create_message(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        message: CreateMessage,
        attachments: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Multipart request. The 'message' part carries the message (JSON) including the sender ('direction' and 'author'); the optional 'attachments' part carries the files to attach (any type).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message : CreateMessage

        attachments : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateMessage, CreateMessageDirection

        client = AsyncFernApi()


        async def main() -> None:
            await client.conversation.create_message(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                message=CreateMessage(
                    direction=CreateMessageDirection.INBOUND,
                    body="Please complete your application with a valid certificate.",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_message(
            municipality_id,
            namespace,
            errand_id,
            message=message,
            attachments=attachments,
            request_options=request_options,
        )
        return _response.data

    async def mark_read(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sent_by: str,
        message_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Marks the given messages as read for the caller's side (derived from the 'X-Sent-By' header). Idempotent, and not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        sent_by : str
            Caller identity (type=adAccount → caseworker, type=partyId → applicant)

        message_ids : typing.Sequence[str]
            Ids of the read messages. Must reference messages on the same errand.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.conversation.mark_read(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                sent_by="joe001doe; type=adAccount",
                message_ids=["f47ac10b-58cc-4372-a567-0e02b2c3d479"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_read(
            municipality_id,
            namespace,
            errand_id,
            sent_by=sent_by,
            message_ids=message_ids,
            request_options=request_options,
        )
        return _response.data

    async def read3(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        message_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Message:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.conversation.read3(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                message_id="messageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read3(
            municipality_id, namespace, errand_id, message_id, request_options=request_options
        )
        return _response.data

    async def stream_attachment_file(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        message_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Streams the attachment file content

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message_id : str

        attachment_id : str
            Attachment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.conversation.stream_attachment_file(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                message_id="messageId",
                attachment_id="attachmentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_attachment_file(
            municipality_id, namespace, errand_id, message_id, attachment_id, request_options=request_options
        )
        return _response.data

    async def unread_count(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sent_by: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnreadCount:
        """
        Returns how many messages addressed to the caller are unread. The caller's side is derived from the 'X-Sent-By' header (type=adAccount → caseworker, type=partyId → applicant). A read-only poll that is not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        sent_by : str
            Caller identity (type=adAccount → caseworker, type=partyId → applicant)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnreadCount
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.conversation.unread_count(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                sent_by="joe001doe; type=adAccount",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unread_count(
            municipality_id, namespace, errand_id, sent_by=sent_by, request_options=request_options
        )
        return _response.data
