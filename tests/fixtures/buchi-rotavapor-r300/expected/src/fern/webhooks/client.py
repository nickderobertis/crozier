

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.webhook import Webhook
from ..types.webhook_event import WebhookEvent
from ..types.webhook_verb import WebhookVerb
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


OMIT = typing.cast(typing.Any, ...)


class WebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhooksClient
        """
        return self._raw_client

    def get_webhook_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Webhook]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            Valid Webhooks response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.get_webhook_list()
        """
        _response = self._raw_client.get_webhook_list(request_options=request_options)
        return _response.data

    def create_webhook(
        self,
        *,
        event: WebhookEvent,
        url: str,
        name: typing.Optional[str] = OMIT,
        verb: typing.Optional[WebhookVerb] = OMIT,
        payload_template: typing.Optional[str] = OMIT,
        additional_headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        disable_cert_check: typing.Optional[bool] = OMIT,
        number_of_calls: typing.Optional[int] = OMIT,
        number_of_errors: typing.Optional[int] = OMIT,
        last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Parameters
        ----------
        event : WebhookEvent
            Name of the event that will trigger this webhook.

        url : str
            The target URL invoked when the event occurs.

        name : typing.Optional[str]
            Name of the webhook subscription.

        verb : typing.Optional[WebhookVerb]
            The HTTP verb to be used when invoking the target URL.

        payload_template : typing.Optional[str]
            The template of the payload to be sent to the webhook target. It can contain placeholders. `"{'SN=','${SerialNo}'}"`. There are generic placeholders that are always available as well as other that are specific to the event.

            Generic Placeholders:
              - SerialNo
              - SysName
              - TimeStamp
              - ProcessTime
              - RunId

            RunStat_all:
              - OldStat
              - NewStat

            Msg_All:
              - MsgNo
              - MsgTxtEn
              - Level

        additional_headers : typing.Optional[typing.Dict[str, str]]
            List of headers. Header values are not allowed to contain placeholders

        disable_cert_check : typing.Optional[bool]
            Skip the TLS certificate valudation. Set this to true if your target server uses a self-signed certificate or if there is no internet connectivity. if there is no Internet connectivity,  webhook does not work.

        number_of_calls : typing.Optional[int]
            Number of calls that were made to the target url since registration.

        number_of_errors : typing.Optional[int]
            Number of unsucessful calls to the target url since registration.

        last_error : typing.Optional[str]
            Most recent error since system start

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Valid Webhook response

        Examples
        --------
        from fern import FernApi, WebhookEvent

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.create_webhook(
            event=WebhookEvent.RUN_STAT_ALL,
            url="url",
        )
        """
        _response = self._raw_client.create_webhook(
            event=event,
            url=url,
            name=name,
            verb=verb,
            payload_template=payload_template,
            additional_headers=additional_headers,
            disable_cert_check=disable_cert_check,
            number_of_calls=number_of_calls,
            number_of_errors=number_of_errors,
            last_error=last_error,
            request_options=request_options,
        )
        return _response.data

    def delete_all_webhooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Webhook]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            Valid Webhooks response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.delete_all_webhooks()
        """
        _response = self._raw_client.delete_all_webhooks(request_options=request_options)
        return _response.data

    def get_webhook(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> Webhook:
        """
        Parameters
        ----------
        name : str
            Webhook name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Valid Webhook response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.get_webhook(
            name="name",
        )
        """
        _response = self._raw_client.get_webhook(name, request_options=request_options)
        return _response.data

    def change_webhook(
        self,
        name_: str,
        *,
        event: WebhookEvent,
        url: str,
        name: typing.Optional[str] = OMIT,
        verb: typing.Optional[WebhookVerb] = OMIT,
        payload_template: typing.Optional[str] = OMIT,
        additional_headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        disable_cert_check: typing.Optional[bool] = OMIT,
        number_of_calls: typing.Optional[int] = OMIT,
        number_of_errors: typing.Optional[int] = OMIT,
        last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Parameters
        ----------
        name_ : str
            Webhook name

        event : WebhookEvent
            Name of the event that will trigger this webhook.

        url : str
            The target URL invoked when the event occurs.

        name : typing.Optional[str]
            Name of the webhook subscription.

        verb : typing.Optional[WebhookVerb]
            The HTTP verb to be used when invoking the target URL.

        payload_template : typing.Optional[str]
            The template of the payload to be sent to the webhook target. It can contain placeholders. `"{'SN=','${SerialNo}'}"`. There are generic placeholders that are always available as well as other that are specific to the event.

            Generic Placeholders:
              - SerialNo
              - SysName
              - TimeStamp
              - ProcessTime
              - RunId

            RunStat_all:
              - OldStat
              - NewStat

            Msg_All:
              - MsgNo
              - MsgTxtEn
              - Level

        additional_headers : typing.Optional[typing.Dict[str, str]]
            List of headers. Header values are not allowed to contain placeholders

        disable_cert_check : typing.Optional[bool]
            Skip the TLS certificate valudation. Set this to true if your target server uses a self-signed certificate or if there is no internet connectivity. if there is no Internet connectivity,  webhook does not work.

        number_of_calls : typing.Optional[int]
            Number of calls that were made to the target url since registration.

        number_of_errors : typing.Optional[int]
            Number of unsucessful calls to the target url since registration.

        last_error : typing.Optional[str]
            Most recent error since system start

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Valid Webhook response

        Examples
        --------
        from fern import FernApi, WebhookEvent

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.change_webhook(
            name_="name",
            event=WebhookEvent.RUN_STAT_ALL,
            url="url",
        )
        """
        _response = self._raw_client.change_webhook(
            name_,
            event=event,
            url=url,
            name=name,
            verb=verb,
            payload_template=payload_template,
            additional_headers=additional_headers,
            disable_cert_check=disable_cert_check,
            number_of_calls=number_of_calls,
            number_of_errors=number_of_errors,
            last_error=last_error,
            request_options=request_options,
        )
        return _response.data

    def delete_webhook(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        name : str
            Webhook name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Valid empty response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.delete_webhook(
            name="name",
        )
        """
        _response = self._raw_client.delete_webhook(name, request_options=request_options)
        return _response.data


class AsyncWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhooksClient
        """
        return self._raw_client

    async def get_webhook_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            Valid Webhooks response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.get_webhook_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook_list(request_options=request_options)
        return _response.data

    async def create_webhook(
        self,
        *,
        event: WebhookEvent,
        url: str,
        name: typing.Optional[str] = OMIT,
        verb: typing.Optional[WebhookVerb] = OMIT,
        payload_template: typing.Optional[str] = OMIT,
        additional_headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        disable_cert_check: typing.Optional[bool] = OMIT,
        number_of_calls: typing.Optional[int] = OMIT,
        number_of_errors: typing.Optional[int] = OMIT,
        last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Parameters
        ----------
        event : WebhookEvent
            Name of the event that will trigger this webhook.

        url : str
            The target URL invoked when the event occurs.

        name : typing.Optional[str]
            Name of the webhook subscription.

        verb : typing.Optional[WebhookVerb]
            The HTTP verb to be used when invoking the target URL.

        payload_template : typing.Optional[str]
            The template of the payload to be sent to the webhook target. It can contain placeholders. `"{'SN=','${SerialNo}'}"`. There are generic placeholders that are always available as well as other that are specific to the event.

            Generic Placeholders:
              - SerialNo
              - SysName
              - TimeStamp
              - ProcessTime
              - RunId

            RunStat_all:
              - OldStat
              - NewStat

            Msg_All:
              - MsgNo
              - MsgTxtEn
              - Level

        additional_headers : typing.Optional[typing.Dict[str, str]]
            List of headers. Header values are not allowed to contain placeholders

        disable_cert_check : typing.Optional[bool]
            Skip the TLS certificate valudation. Set this to true if your target server uses a self-signed certificate or if there is no internet connectivity. if there is no Internet connectivity,  webhook does not work.

        number_of_calls : typing.Optional[int]
            Number of calls that were made to the target url since registration.

        number_of_errors : typing.Optional[int]
            Number of unsucessful calls to the target url since registration.

        last_error : typing.Optional[str]
            Most recent error since system start

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Valid Webhook response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, WebhookEvent

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.create_webhook(
                event=WebhookEvent.RUN_STAT_ALL,
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook(
            event=event,
            url=url,
            name=name,
            verb=verb,
            payload_template=payload_template,
            additional_headers=additional_headers,
            disable_cert_check=disable_cert_check,
            number_of_calls=number_of_calls,
            number_of_errors=number_of_errors,
            last_error=last_error,
            request_options=request_options,
        )
        return _response.data

    async def delete_all_webhooks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            Valid Webhooks response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.delete_all_webhooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_all_webhooks(request_options=request_options)
        return _response.data

    async def get_webhook(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> Webhook:
        """
        Parameters
        ----------
        name : str
            Webhook name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Valid Webhook response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.get_webhook(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook(name, request_options=request_options)
        return _response.data

    async def change_webhook(
        self,
        name_: str,
        *,
        event: WebhookEvent,
        url: str,
        name: typing.Optional[str] = OMIT,
        verb: typing.Optional[WebhookVerb] = OMIT,
        payload_template: typing.Optional[str] = OMIT,
        additional_headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        disable_cert_check: typing.Optional[bool] = OMIT,
        number_of_calls: typing.Optional[int] = OMIT,
        number_of_errors: typing.Optional[int] = OMIT,
        last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Parameters
        ----------
        name_ : str
            Webhook name

        event : WebhookEvent
            Name of the event that will trigger this webhook.

        url : str
            The target URL invoked when the event occurs.

        name : typing.Optional[str]
            Name of the webhook subscription.

        verb : typing.Optional[WebhookVerb]
            The HTTP verb to be used when invoking the target URL.

        payload_template : typing.Optional[str]
            The template of the payload to be sent to the webhook target. It can contain placeholders. `"{'SN=','${SerialNo}'}"`. There are generic placeholders that are always available as well as other that are specific to the event.

            Generic Placeholders:
              - SerialNo
              - SysName
              - TimeStamp
              - ProcessTime
              - RunId

            RunStat_all:
              - OldStat
              - NewStat

            Msg_All:
              - MsgNo
              - MsgTxtEn
              - Level

        additional_headers : typing.Optional[typing.Dict[str, str]]
            List of headers. Header values are not allowed to contain placeholders

        disable_cert_check : typing.Optional[bool]
            Skip the TLS certificate valudation. Set this to true if your target server uses a self-signed certificate or if there is no internet connectivity. if there is no Internet connectivity,  webhook does not work.

        number_of_calls : typing.Optional[int]
            Number of calls that were made to the target url since registration.

        number_of_errors : typing.Optional[int]
            Number of unsucessful calls to the target url since registration.

        last_error : typing.Optional[str]
            Most recent error since system start

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Valid Webhook response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, WebhookEvent

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.change_webhook(
                name_="name",
                event=WebhookEvent.RUN_STAT_ALL,
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_webhook(
            name_,
            event=event,
            url=url,
            name=name,
            verb=verb,
            payload_template=payload_template,
            additional_headers=additional_headers,
            disable_cert_check=disable_cert_check,
            number_of_calls=number_of_calls,
            number_of_errors=number_of_errors,
            last_error=last_error,
            request_options=request_options,
        )
        return _response.data

    async def delete_webhook(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        name : str
            Webhook name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Valid empty response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.delete_webhook(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook(name, request_options=request_options)
        return _response.data
