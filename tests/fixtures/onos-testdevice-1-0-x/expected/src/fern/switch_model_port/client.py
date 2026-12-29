

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.switch_model_port import SwitchModelPort
from ..types.switch_model_port_list import SwitchModelPortList
from ..types.switch_model_port_speeds import SwitchModelPortSpeeds
from .raw_client import AsyncRawSwitchModelPortClient, RawSwitchModelPortClient


OMIT = typing.cast(typing.Any, ...)


class SwitchModelPortClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchModelPortClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchModelPortClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchModelPortClient
        """
        return self._raw_client

    def get_switch_model_port_list(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModelPortList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelPortList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_port.get_switch_model_port_list(
            target="target",
            switch_model_id="switch-model-id",
        )
        """
        _response = self._raw_client.get_switch_model_port_list(
            target, switch_model_id, request_options=request_options
        )
        return _response.data

    def get_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchModelPort:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelPort
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_port.get_switch_model_port(
            target="target",
            switch_model_id="switch-model-id",
            cage_number="cage-number",
        )
        """
        _response = self._raw_client.get_switch_model_port(
            target, switch_model_id, cage_number, request_options=request_options
        )
        return _response.data

    def post_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number_: str,
        *,
        cage_number: int,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        max_channel: typing.Optional[int] = OMIT,
        speeds: typing.Optional[SwitchModelPortSpeeds] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number_ : str
            key {cage-number}

        cage_number : int
            identifier of the cage - physical port on switch

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        max_channel : typing.Optional[int]
            A splitter can divide the port in to channels.
            The default value 0 indicates the port is not channelizable

        speeds : typing.Optional[SwitchModelPortSpeeds]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_port.post_switch_model_port(
            target="target",
            switch_model_id="switch-model-id",
            cage_number_="cage-number",
            cage_number=1,
        )
        """
        _response = self._raw_client.post_switch_model_port(
            target,
            switch_model_id,
            cage_number_,
            cage_number=cage_number,
            description=description,
            display_name=display_name,
            max_channel=max_channel,
            speeds=speeds,
            request_options=request_options,
        )
        return _response.data

    def delete_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_port.delete_switch_model_port(
            target="target",
            switch_model_id="switch-model-id",
            cage_number="cage-number",
        )
        """
        _response = self._raw_client.delete_switch_model_port(
            target, switch_model_id, cage_number, request_options=request_options
        )
        return _response.data


class AsyncSwitchModelPortClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchModelPortClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchModelPortClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchModelPortClient
        """
        return self._raw_client

    async def get_switch_model_port_list(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModelPortList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelPortList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_port.get_switch_model_port_list(
                target="target",
                switch_model_id="switch-model-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model_port_list(
            target, switch_model_id, request_options=request_options
        )
        return _response.data

    async def get_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchModelPort:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelPort
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_port.get_switch_model_port(
                target="target",
                switch_model_id="switch-model-id",
                cage_number="cage-number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model_port(
            target, switch_model_id, cage_number, request_options=request_options
        )
        return _response.data

    async def post_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number_: str,
        *,
        cage_number: int,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        max_channel: typing.Optional[int] = OMIT,
        speeds: typing.Optional[SwitchModelPortSpeeds] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number_ : str
            key {cage-number}

        cage_number : int
            identifier of the cage - physical port on switch

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        max_channel : typing.Optional[int]
            A splitter can divide the port in to channels.
            The default value 0 indicates the port is not channelizable

        speeds : typing.Optional[SwitchModelPortSpeeds]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_port.post_switch_model_port(
                target="target",
                switch_model_id="switch-model-id",
                cage_number_="cage-number",
                cage_number=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_switch_model_port(
            target,
            switch_model_id,
            cage_number_,
            cage_number=cage_number,
            description=description,
            display_name=display_name,
            max_channel=max_channel,
            speeds=speeds,
            request_options=request_options,
        )
        return _response.data

    async def delete_switch_model_port(
        self,
        target: str,
        switch_model_id: str,
        cage_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        cage_number : str
            key {cage-number}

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_port.delete_switch_model_port(
                target="target",
                switch_model_id="switch-model-id",
                cage_number="cage-number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_switch_model_port(
            target, switch_model_id, cage_number, request_options=request_options
        )
        return _response.data
