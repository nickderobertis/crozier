

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from ..types.switch_port import SwitchPort
from ..types.switch_port_list import SwitchPortList
from .raw_client import AsyncRawSwitchPortClient, RawSwitchPortClient


OMIT = typing.cast(typing.Any, ...)


class SwitchPortClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchPortClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchPortClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchPortClient
        """
        return self._raw_client

    def get_switch_port_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchPortList:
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
        SwitchPortList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_port.get_switch_port_list(
            target="target",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.get_switch_port_list(target, switch_id, request_options=request_options)
        return _response.data

    def get_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchPort:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchPort
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_port.get_switch_port(
            target="target",
            switch_id="switch-id",
            cage_number="cage-number",
            channel_number="channel-number",
        )
        """
        _response = self._raw_client.get_switch_port(
            target, switch_id, cage_number, channel_number, request_options=request_options
        )
        return _response.data

    def post_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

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
        client.switch_port.post_switch_port(
            target="target",
            switch_id="switch-id",
            cage_number_="cage-number",
            channel_number_="channel-number",
            cage_number=1,
            channel_number=1,
            speed="speed",
        )
        """
        _response = self._raw_client.post_switch_port(
            target,
            switch_id,
            cage_number_,
            channel_number_,
            cage_number=cage_number,
            channel_number=channel_number,
            speed=speed,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    def delete_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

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
        client.switch_port.delete_switch_port(
            target="target",
            switch_id="switch-id",
            cage_number="cage-number",
            channel_number="channel-number",
        )
        """
        _response = self._raw_client.delete_switch_port(
            target, switch_id, cage_number, channel_number, request_options=request_options
        )
        return _response.data

    def get_switch_port_cage_number_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            Leaf selection response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_port.get_switch_port_cage_number_leaf_selection(
            target="target",
            switch_id="switch-id",
            cage_number_="cage-number",
            channel_number_="channel-number",
            cage_number=1,
            channel_number=1,
            speed="speed",
        )
        """
        _response = self._raw_client.get_switch_port_cage_number_leaf_selection(
            target,
            switch_id,
            cage_number_,
            channel_number_,
            cage_number=cage_number,
            channel_number=channel_number,
            speed=speed,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    def get_switch_port_speed_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            Leaf selection response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_port.get_switch_port_speed_leaf_selection(
            target="target",
            switch_id="switch-id",
            cage_number_="cage-number",
            channel_number_="channel-number",
            cage_number=1,
            channel_number=1,
            speed="speed",
        )
        """
        _response = self._raw_client.get_switch_port_speed_leaf_selection(
            target,
            switch_id,
            cage_number_,
            channel_number_,
            cage_number=cage_number,
            channel_number=channel_number,
            speed=speed,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data


class AsyncSwitchPortClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchPortClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchPortClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchPortClient
        """
        return self._raw_client

    async def get_switch_port_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchPortList:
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
        SwitchPortList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_port.get_switch_port_list(
                target="target",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_port_list(target, switch_id, request_options=request_options)
        return _response.data

    async def get_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchPort:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchPort
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_port.get_switch_port(
                target="target",
                switch_id="switch-id",
                cage_number="cage-number",
                channel_number="channel-number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_port(
            target, switch_id, cage_number, channel_number, request_options=request_options
        )
        return _response.data

    async def post_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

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
            await client.switch_port.post_switch_port(
                target="target",
                switch_id="switch-id",
                cage_number_="cage-number",
                channel_number_="channel-number",
                cage_number=1,
                channel_number=1,
                speed="speed",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_switch_port(
            target,
            switch_id,
            cage_number_,
            channel_number_,
            cage_number=cage_number,
            channel_number=channel_number,
            speed=speed,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    async def delete_switch_port(
        self,
        target: str,
        switch_id: str,
        cage_number: str,
        channel_number: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number : str
            key {cage-number}

        channel_number : str
            key {channel-number}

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
            await client.switch_port.delete_switch_port(
                target="target",
                switch_id="switch-id",
                cage_number="cage-number",
                channel_number="channel-number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_switch_port(
            target, switch_id, cage_number, channel_number, request_options=request_options
        )
        return _response.data

    async def get_switch_port_cage_number_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            Leaf selection response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_port.get_switch_port_cage_number_leaf_selection(
                target="target",
                switch_id="switch-id",
                cage_number_="cage-number",
                channel_number_="channel-number",
                cage_number=1,
                channel_number=1,
                speed="speed",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_port_cage_number_leaf_selection(
            target,
            switch_id,
            cage_number_,
            channel_number_,
            cage_number=cage_number,
            channel_number=channel_number,
            speed=speed,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    async def get_switch_port_speed_leaf_selection(
        self,
        target: str,
        switch_id: str,
        cage_number_: str,
        channel_number_: str,
        *,
        cage_number: int,
        channel_number: int,
        speed: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        cage_number_ : str
            key {cage-number}

        channel_number_ : str
            key {channel-number}

        cage_number : int
            reference to the cage-number of the port in the switch model

        channel_number : int
            reference to the channel-number of the port in the switch model.
            The value cannot exceed the max-channels of the corresponding port in the switch-model

        speed : str
            configured port speed. Valid values must obey the leafref, and then the must rule - which
            means it can only be one of the values of the corresponding switch-model-port

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            Leaf selection response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_port.get_switch_port_speed_leaf_selection(
                target="target",
                switch_id="switch-id",
                cage_number_="cage-number",
                channel_number_="channel-number",
                cage_number=1,
                channel_number=1,
                speed="speed",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_port_speed_leaf_selection(
            target,
            switch_id,
            cage_number_,
            channel_number_,
            cage_number=cage_number,
            channel_number=channel_number,
            speed=speed,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data
