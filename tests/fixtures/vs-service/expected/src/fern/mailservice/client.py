

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.google_protobuf_timestamp import GoogleProtobufTimestamp
from ..types.mail_v1attachment import MailV1Attachment
from ..types.mail_v1claim_all_request import MailV1ClaimAllRequest
from ..types.mail_v1claim_all_response import MailV1ClaimAllResponse
from ..types.mail_v1claim_response import MailV1ClaimResponse
from ..types.mail_v1compose_kit_mail_response import MailV1ComposeKitMailResponse
from ..types.mail_v1compose_mail_response import MailV1ComposeMailResponse
from ..types.mail_v1list_mail_response import MailV1ListMailResponse
from ..types.mail_v1mark_read_response import MailV1MarkReadResponse
from ..types.mail_v1revoke_mail_response import MailV1RevokeMailResponse
from .raw_client import AsyncRawMailserviceClient, RawMailserviceClient


OMIT = typing.cast(typing.Any, ...)


class MailserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMailserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMailserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMailserviceClient
        """
        return self._raw_client

    def listmail(self, *, request_options: typing.Optional[RequestOptions] = None) -> MailV1ListMailResponse:
        """
        Returns targeted mails (recipient == caller) and broadcasts. State is
         derived: no claim row → UNREAD; revoked/expired computed at read.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ListMailResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.listmail()
        """
        _response = self._raw_client.listmail(request_options=request_options)
        return _response.data

    def claim(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1ClaimResponse:
        """
        The claimed row is written before physical delivery (VintageAPI grants by
         reading Mongo). Not claimable when the mail has no attachments, is expired,
         or was revoked before the claim.

         Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - FAILED_PRECONDITION (412): nothing to claim, expired, or revoked
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ClaimResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.claim(
            mail_id_path_param="mail_id",
            mail_id="mail_id",
        )
        """
        _response = self._raw_client.claim(mail_id_path_param, mail_id=mail_id, request_options=request_options)
        return _response.data

    def markread(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1MarkReadResponse:
        """
        Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1MarkReadResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.markread(
            mail_id_path_param="mail_id",
            mail_id="mail_id",
        )
        """
        _response = self._raw_client.markread(mail_id_path_param, mail_id=mail_id, request_options=request_options)
        return _response.data

    def revokemail(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1RevokeMailResponse:
        """
        Sets the revoked flag on the document (not on claims). Non-claimers lose
         access (status revoked at read); already-claimed grants are NOT rolled back.

         Errors:
           - NOT_FOUND (404): mail not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1RevokeMailResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.revokemail(
            mail_id_path_param="mail_id",
            mail_id="mail_id",
        )
        """
        _response = self._raw_client.revokemail(mail_id_path_param, mail_id=mail_id, request_options=request_options)
        return _response.data

    def claimall(
        self, *, request: MailV1ClaimAllRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1ClaimAllResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request : MailV1ClaimAllRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ClaimAllResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.claimall(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.claimall(request=request, request_options=request_options)
        return _response.data

    def composemail(
        self,
        *,
        title: str,
        body: str,
        attachments: typing.Optional[typing.Sequence[MailV1Attachment]] = OMIT,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MailV1ComposeMailResponse:
        """
        Broadcast creates ONE document with recipient "broadcast"; there is no
         fan-out (per-player claim rows are created lazily on read/claim). An empty
         attachments list is a pure notification. Optional idempotency_key makes the
         call retry-safe: the same key returns the same mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty title/body, or bad attachment
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        title : str

        body : str

        attachments : typing.Optional[typing.Sequence[MailV1Attachment]]

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ComposeMailResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.composemail(
            title="title",
            body="body",
        )
        """
        _response = self._raw_client.composemail(
            title=title,
            body=body,
            attachments=attachments,
            expires_at=expires_at,
            idempotency_key=idempotency_key,
            broadcast=broadcast,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    def composekitmail(
        self,
        *,
        kit_id: str,
        title: str,
        body: str,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MailV1ComposeKitMailResponse:
        """
        The kit is expanded at compose time into item attachments (game_code +
         type + quantity + attr_snapshot carried through as-is); the kit reference
         itself is never stored on the mail. A kit that was never captured is
         NOT_FOUND; a captured-but-empty kit is FAILED_PRECONDITION (an empty kit is
         treated as missing — a claimless kit-mail is never created). Optional
         idempotency_key makes the call retry-safe: the same key returns the same
         mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty kit_id/title/body
           - NOT_FOUND (404): kit was never captured
           - FAILED_PRECONDITION (412): kit is empty (nothing to grant)
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_id : str
            Code of a captured kit; expanded into item attachments at compose time.

        title : str

        body : str

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ComposeKitMailResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mailservice.composekitmail(
            kit_id="kit_id",
            title="title",
            body="body",
        )
        """
        _response = self._raw_client.composekitmail(
            kit_id=kit_id,
            title=title,
            body=body,
            expires_at=expires_at,
            idempotency_key=idempotency_key,
            broadcast=broadcast,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data


class AsyncMailserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMailserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMailserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMailserviceClient
        """
        return self._raw_client

    async def listmail(self, *, request_options: typing.Optional[RequestOptions] = None) -> MailV1ListMailResponse:
        """
        Returns targeted mails (recipient == caller) and broadcasts. State is
         derived: no claim row → UNREAD; revoked/expired computed at read.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ListMailResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.listmail()


        asyncio.run(main())
        """
        _response = await self._raw_client.listmail(request_options=request_options)
        return _response.data

    async def claim(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1ClaimResponse:
        """
        The claimed row is written before physical delivery (VintageAPI grants by
         reading Mongo). Not claimable when the mail has no attachments, is expired,
         or was revoked before the claim.

         Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - FAILED_PRECONDITION (412): nothing to claim, expired, or revoked
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ClaimResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.claim(
                mail_id_path_param="mail_id",
                mail_id="mail_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.claim(mail_id_path_param, mail_id=mail_id, request_options=request_options)
        return _response.data

    async def markread(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1MarkReadResponse:
        """
        Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1MarkReadResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.markread(
                mail_id_path_param="mail_id",
                mail_id="mail_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.markread(
            mail_id_path_param, mail_id=mail_id, request_options=request_options
        )
        return _response.data

    async def revokemail(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1RevokeMailResponse:
        """
        Sets the revoked flag on the document (not on claims). Non-claimers lose
         access (status revoked at read); already-claimed grants are NOT rolled back.

         Errors:
           - NOT_FOUND (404): mail not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1RevokeMailResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.revokemail(
                mail_id_path_param="mail_id",
                mail_id="mail_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revokemail(
            mail_id_path_param, mail_id=mail_id, request_options=request_options
        )
        return _response.data

    async def claimall(
        self, *, request: MailV1ClaimAllRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> MailV1ClaimAllResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request : MailV1ClaimAllRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ClaimAllResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.claimall(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.claimall(request=request, request_options=request_options)
        return _response.data

    async def composemail(
        self,
        *,
        title: str,
        body: str,
        attachments: typing.Optional[typing.Sequence[MailV1Attachment]] = OMIT,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MailV1ComposeMailResponse:
        """
        Broadcast creates ONE document with recipient "broadcast"; there is no
         fan-out (per-player claim rows are created lazily on read/claim). An empty
         attachments list is a pure notification. Optional idempotency_key makes the
         call retry-safe: the same key returns the same mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty title/body, or bad attachment
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        title : str

        body : str

        attachments : typing.Optional[typing.Sequence[MailV1Attachment]]

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ComposeMailResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.composemail(
                title="title",
                body="body",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.composemail(
            title=title,
            body=body,
            attachments=attachments,
            expires_at=expires_at,
            idempotency_key=idempotency_key,
            broadcast=broadcast,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    async def composekitmail(
        self,
        *,
        kit_id: str,
        title: str,
        body: str,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MailV1ComposeKitMailResponse:
        """
        The kit is expanded at compose time into item attachments (game_code +
         type + quantity + attr_snapshot carried through as-is); the kit reference
         itself is never stored on the mail. A kit that was never captured is
         NOT_FOUND; a captured-but-empty kit is FAILED_PRECONDITION (an empty kit is
         treated as missing — a claimless kit-mail is never created). Optional
         idempotency_key makes the call retry-safe: the same key returns the same
         mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty kit_id/title/body
           - NOT_FOUND (404): kit was never captured
           - FAILED_PRECONDITION (412): kit is empty (nothing to grant)
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_id : str
            Code of a captured kit; expanded into item attachments at compose time.

        title : str

        body : str

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailV1ComposeKitMailResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mailservice.composekitmail(
                kit_id="kit_id",
                title="title",
                body="body",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.composekitmail(
            kit_id=kit_id,
            title=title,
            body=body,
            expires_at=expires_at,
            idempotency_key=idempotency_key,
            broadcast=broadcast,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data
