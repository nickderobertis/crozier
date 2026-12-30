

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from .raw_client import AsyncRawSwitchModelIdClient, RawSwitchModelIdClient


class SwitchModelIdClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchModelIdClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchModelIdClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchModelIdClient
        """
        return self._raw_client

    def get_switch_model_id_values_leafref(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_id.get_switch_model_id_values_leafref(
            target="target",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.get_switch_model_id_values_leafref(
            target, switch_id, request_options=request_options
        )
        return _response.data


class AsyncSwitchModelIdClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchModelIdClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchModelIdClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchModelIdClient
        """
        return self._raw_client

    async def get_switch_model_id_values_leafref(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_id.get_switch_model_id_values_leafref(
                target="target",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model_id_values_leafref(
            target, switch_id, request_options=request_options
        )
        return _response.data
