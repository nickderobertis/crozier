

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTriggersClient, RawTriggersClient
from .types.issue_trigger_address_response import IssueTriggerAddressResponse
from .types.issue_trigger_hook_response import IssueTriggerHookResponse
from .types.list_trigger_inbound_response import ListTriggerInboundResponse


class TriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTriggersClient
        """
        return self._raw_client

    def list_trigger_inbound(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListTriggerInboundResponse:
        """
        Whether a trigger can be started by email on this installation, and the caller's triggers that have a link or an address. A link is listed without its secret, which is answered once, when it is issued. An address is listed whole, since a person forwards to it again. A key's token lists the triggers its grants cover `topos:trigger.update` on. The personal context only, where every trigger is applied.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTriggerInboundResponse
            Whether email is on, and the caller's links and addresses, oldest first.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.list_trigger_inbound()
        """
        _response = self._raw_client.list_trigger_inbound(request_options=request_options)
        return _response.data

    def issue_trigger_address(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueTriggerAddressResponse:
        """
        Gives the caller's trigger its own email address, replacing the one it had, which stops working. The trigger fires on events of product `mail` and verb `received`. A message sent or forwarded to the address starts the trigger with its sender as the event's `actor`, and `payload.from`, `payload.subject`, `payload.text`, the message without its quoted reply, at most 16 KiB, and `payload.attachments`: the first 5 files by name, type and size, and a text file's first 2 KiB. An address starts at most 30 runs a day.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueTriggerAddressResponse
            The address.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.issue_trigger_address(
            trigger_id="trigger_id",
        )
        """
        _response = self._raw_client.issue_trigger_address(trigger_id, request_options=request_options)
        return _response.data

    def remove_trigger_address(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Turns the trigger's address off, so mail to it starts nothing. Turning off an address that is not there is no error.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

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
        client.triggers.remove_trigger_address(
            trigger_id="trigger_id",
        )
        """
        _response = self._raw_client.remove_trigger_address(trigger_id, request_options=request_options)
        return _response.data

    def issue_trigger_hook(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueTriggerHookResponse:
        """
        Gives the caller's trigger its own link, replacing the one it had, which stops working. The trigger fires on events of product `webhook` and verb `received`. The link is answered here alone: the platform keeps a hash of its secret. A `POST` to the link, signed out, starts the trigger with what was sent: JSON, text or a form of at most 16 KiB, as the event's `payload.body`, and its type as `payload.content_type`. An `Idempotency-Key` on the post is the event's id, so a retry starts one run. A link starts at most 10 runs a minute and answers `429` past that; it answers `202` once the trigger took the post, `404` for a link that is not there, `409` for a paused trigger, `413` past the size, `415` for another type, and `503` when the run could not start, to be sent again.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueTriggerHookResponse
            The link, answered once.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.issue_trigger_hook(
            trigger_id="trigger_id",
        )
        """
        _response = self._raw_client.issue_trigger_hook(trigger_id, request_options=request_options)
        return _response.data

    def remove_trigger_hook(self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Turns the trigger's link off, so a post to it starts nothing. Turning off a link that is not there is no error.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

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
        client.triggers.remove_trigger_hook(
            trigger_id="trigger_id",
        )
        """
        _response = self._raw_client.remove_trigger_hook(trigger_id, request_options=request_options)
        return _response.data


class AsyncTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTriggersClient
        """
        return self._raw_client

    async def list_trigger_inbound(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListTriggerInboundResponse:
        """
        Whether a trigger can be started by email on this installation, and the caller's triggers that have a link or an address. A link is listed without its secret, which is answered once, when it is issued. An address is listed whole, since a person forwards to it again. A key's token lists the triggers its grants cover `topos:trigger.update` on. The personal context only, where every trigger is applied.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTriggerInboundResponse
            Whether email is on, and the caller's links and addresses, oldest first.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.list_trigger_inbound()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_trigger_inbound(request_options=request_options)
        return _response.data

    async def issue_trigger_address(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueTriggerAddressResponse:
        """
        Gives the caller's trigger its own email address, replacing the one it had, which stops working. The trigger fires on events of product `mail` and verb `received`. A message sent or forwarded to the address starts the trigger with its sender as the event's `actor`, and `payload.from`, `payload.subject`, `payload.text`, the message without its quoted reply, at most 16 KiB, and `payload.attachments`: the first 5 files by name, type and size, and a text file's first 2 KiB. An address starts at most 30 runs a day.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueTriggerAddressResponse
            The address.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.issue_trigger_address(
                trigger_id="trigger_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_trigger_address(trigger_id, request_options=request_options)
        return _response.data

    async def remove_trigger_address(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Turns the trigger's address off, so mail to it starts nothing. Turning off an address that is not there is no error.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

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
            await client.triggers.remove_trigger_address(
                trigger_id="trigger_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_trigger_address(trigger_id, request_options=request_options)
        return _response.data

    async def issue_trigger_hook(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueTriggerHookResponse:
        """
        Gives the caller's trigger its own link, replacing the one it had, which stops working. The trigger fires on events of product `webhook` and verb `received`. The link is answered here alone: the platform keeps a hash of its secret. A `POST` to the link, signed out, starts the trigger with what was sent: JSON, text or a form of at most 16 KiB, as the event's `payload.body`, and its type as `payload.content_type`. An `Idempotency-Key` on the post is the event's id, so a retry starts one run. A link starts at most 10 runs a minute and answers `429` past that; it answers `202` once the trigger took the post, `404` for a link that is not there, `409` for a paused trigger, `413` past the size, `415` for another type, and `503` when the run could not start, to be sent again.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueTriggerHookResponse
            The link, answered once.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.issue_trigger_hook(
                trigger_id="trigger_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_trigger_hook(trigger_id, request_options=request_options)
        return _response.data

    async def remove_trigger_hook(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Turns the trigger's link off, so a post to it starts nothing. Turning off a link that is not there is no error.

        Parameters
        ----------
        trigger_id : str
            A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.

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
            await client.triggers.remove_trigger_hook(
                trigger_id="trigger_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_trigger_hook(trigger_id, request_options=request_options)
        return _response.data
