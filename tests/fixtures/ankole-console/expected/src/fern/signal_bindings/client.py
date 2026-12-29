

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.json_value import JsonValue
from ..types.signal_adapter_list_response import SignalAdapterListResponse
from ..types.signal_binding_detail_response import SignalBindingDetailResponse
from ..types.signal_binding_list_response import SignalBindingListResponse
from ..types.signal_binding_response import SignalBindingResponse
from ..types.signal_channel_standing_orders_response import SignalChannelStandingOrdersResponse
from ..types.signal_delivery_requeue_response import SignalDeliveryRequeueResponse
from .raw_client import AsyncRawSignalBindingsClient, RawSignalBindingsClient
from .types.signal_binding_update_request_group_message_mode import SignalBindingUpdateRequestGroupMessageMode
from .types.signal_binding_update_request_unmatched_sender_policy import SignalBindingUpdateRequestUnmatchedSenderPolicy
from .types.signal_binding_write_request_group_message_mode import SignalBindingWriteRequestGroupMessageMode
from .types.signal_binding_write_request_unmatched_sender_policy import SignalBindingWriteRequestUnmatchedSenderPolicy


OMIT = typing.cast(typing.Any, ...)


class SignalBindingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSignalBindingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSignalBindingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSignalBindingsClient
        """
        return self._raw_client

    def ankole_web_signal_binding_controller_show_channel_standing_orders(
        self, channel_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalChannelStandingOrdersResponse:
        """
        Parameters
        ----------
        channel_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalChannelStandingOrdersResponse
            Standing orders

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_show_channel_standing_orders(
            channel_id="channel_id",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_show_channel_standing_orders(
            channel_id, request_options=request_options
        )
        return _response.data

    def ankole_web_signal_binding_controller_put_channel_standing_orders(
        self, channel_id: str, *, orders: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalChannelStandingOrdersResponse:
        """
        Parameters
        ----------
        channel_id : str


        orders : str
            Full replacement standing-orders text; empty clears them.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalChannelStandingOrdersResponse
            Standing orders

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_put_channel_standing_orders(
            channel_id="channel_id",
            orders="orders",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_put_channel_standing_orders(
            channel_id, orders=orders, request_options=request_options
        )
        return _response.data

    def ankole_web_signal_binding_controller_index(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalBindingListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingListResponse
            Signal bindings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_index()
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_index(
            agent=agent, request_options=request_options
        )
        return _response.data

    def ankole_web_signal_binding_controller_adapters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalAdapterListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalAdapterListResponse
            Signal adapters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_adapters()
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_adapters(request_options=request_options)
        return _response.data

    def ankole_web_signal_binding_controller_show(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalBindingDetailResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingDetailResponse
            Signal binding

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_show(
            agent_uid="agent_uid",
            binding_name="binding_name",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_show(
            agent_uid, binding_name, request_options=request_options
        )
        return _response.data

    def ankole_web_signal_binding_controller_delete(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalBindingResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingResponse
            Signal binding

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_delete(
            agent_uid="agent_uid",
            binding_name="binding_name",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_delete(
            agent_uid, binding_name, request_options=request_options
        )
        return _response.data

    def ankole_web_signal_binding_controller_update_binding(
        self,
        agent_uid: str,
        binding_name: str,
        *,
        target_agent_uid: str,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingUpdateRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalBindingResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        target_agent_uid : str

        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingUpdateRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingResponse
            Signal binding

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_update_binding(
            agent_uid="agent_uid",
            binding_name="binding_name",
            target_agent_uid="target_agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_update_binding(
            agent_uid,
            binding_name,
            target_agent_uid=target_agent_uid,
            config=config,
            group_message_mode=group_message_mode,
            unmatched_sender_policy=unmatched_sender_policy,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_signal_binding_controller_put_binding(
        self,
        agent_uid: str,
        adapter_id: str,
        binding_name: str,
        *,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingWriteRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalBindingResponse:
        """
        Parameters
        ----------
        agent_uid : str


        adapter_id : str


        binding_name : str


        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingWriteRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingResponse
            Signal binding

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_put_binding(
            agent_uid="agent_uid",
            adapter_id="adapter_id",
            binding_name="binding_name",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_put_binding(
            agent_uid,
            adapter_id,
            binding_name,
            config=config,
            group_message_mode=group_message_mode,
            unmatched_sender_policy=unmatched_sender_policy,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_signal_binding_controller_requeue_delivery(
        self,
        agent_uid: str,
        *,
        binding_name: str,
        outbound_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalDeliveryRequeueResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str

        outbound_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDeliveryRequeueResponse
            Delivery requeued

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_bindings.ankole_web_signal_binding_controller_requeue_delivery(
            agent_uid="agent_uid",
            binding_name="binding_name",
            outbound_key="outbound_key",
        )
        """
        _response = self._raw_client.ankole_web_signal_binding_controller_requeue_delivery(
            agent_uid, binding_name=binding_name, outbound_key=outbound_key, request_options=request_options
        )
        return _response.data


class AsyncSignalBindingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSignalBindingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSignalBindingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSignalBindingsClient
        """
        return self._raw_client

    async def ankole_web_signal_binding_controller_show_channel_standing_orders(
        self, channel_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalChannelStandingOrdersResponse:
        """
        Parameters
        ----------
        channel_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalChannelStandingOrdersResponse
            Standing orders

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_show_channel_standing_orders(
                channel_id="channel_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_show_channel_standing_orders(
            channel_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_signal_binding_controller_put_channel_standing_orders(
        self, channel_id: str, *, orders: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalChannelStandingOrdersResponse:
        """
        Parameters
        ----------
        channel_id : str


        orders : str
            Full replacement standing-orders text; empty clears them.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalChannelStandingOrdersResponse
            Standing orders

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_put_channel_standing_orders(
                channel_id="channel_id",
                orders="orders",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_put_channel_standing_orders(
            channel_id, orders=orders, request_options=request_options
        )
        return _response.data

    async def ankole_web_signal_binding_controller_index(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalBindingListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingListResponse
            Signal bindings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_index(
            agent=agent, request_options=request_options
        )
        return _response.data

    async def ankole_web_signal_binding_controller_adapters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalAdapterListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalAdapterListResponse
            Signal adapters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_adapters()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_adapters(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_signal_binding_controller_show(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalBindingDetailResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingDetailResponse
            Signal binding

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_show(
                agent_uid="agent_uid",
                binding_name="binding_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_show(
            agent_uid, binding_name, request_options=request_options
        )
        return _response.data

    async def ankole_web_signal_binding_controller_delete(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalBindingResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingResponse
            Signal binding

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_delete(
                agent_uid="agent_uid",
                binding_name="binding_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_delete(
            agent_uid, binding_name, request_options=request_options
        )
        return _response.data

    async def ankole_web_signal_binding_controller_update_binding(
        self,
        agent_uid: str,
        binding_name: str,
        *,
        target_agent_uid: str,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingUpdateRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalBindingResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        target_agent_uid : str

        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingUpdateRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingResponse
            Signal binding

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_update_binding(
                agent_uid="agent_uid",
                binding_name="binding_name",
                target_agent_uid="target_agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_update_binding(
            agent_uid,
            binding_name,
            target_agent_uid=target_agent_uid,
            config=config,
            group_message_mode=group_message_mode,
            unmatched_sender_policy=unmatched_sender_policy,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_signal_binding_controller_put_binding(
        self,
        agent_uid: str,
        adapter_id: str,
        binding_name: str,
        *,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingWriteRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalBindingResponse:
        """
        Parameters
        ----------
        agent_uid : str


        adapter_id : str


        binding_name : str


        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingWriteRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalBindingResponse
            Signal binding

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_put_binding(
                agent_uid="agent_uid",
                adapter_id="adapter_id",
                binding_name="binding_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_put_binding(
            agent_uid,
            adapter_id,
            binding_name,
            config=config,
            group_message_mode=group_message_mode,
            unmatched_sender_policy=unmatched_sender_policy,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_signal_binding_controller_requeue_delivery(
        self,
        agent_uid: str,
        *,
        binding_name: str,
        outbound_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalDeliveryRequeueResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str

        outbound_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDeliveryRequeueResponse
            Delivery requeued

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_bindings.ankole_web_signal_binding_controller_requeue_delivery(
                agent_uid="agent_uid",
                binding_name="binding_name",
                outbound_key="outbound_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_signal_binding_controller_requeue_delivery(
            agent_uid, binding_name=binding_name, outbound_key=outbound_key, request_options=request_options
        )
        return _response.data
