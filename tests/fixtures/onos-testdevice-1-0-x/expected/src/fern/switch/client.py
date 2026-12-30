

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.switch import Switch
from ..types.switch_attribute_list import SwitchAttributeList
from ..types.switch_list import SwitchList
from ..types.switch_port_list import SwitchPortList
from ..types.switch_state import SwitchState
from .raw_client import AsyncRawSwitchClient, RawSwitchClient


OMIT = typing.cast(typing.Any, ...)


class SwitchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchClient
        """
        return self._raw_client

    def get_switch_list(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> SwitchList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch.get_switch_list(
            target="target",
        )
        """
        _response = self._raw_client.get_switch_list(target, request_options=request_options)
        return _response.data

    def get_switch(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Switch:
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
        Switch
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch.get_switch(
            target="target",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.get_switch(target, switch_id, request_options=request_options)
        return _response.data

    def post_switch(
        self,
        target: str,
        switch_id_: str,
        *,
        model_id: str,
        switch_id: str,
        attribute: typing.Optional[SwitchAttributeList] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        host_local_agent: typing.Optional[str] = OMIT,
        port: typing.Optional[SwitchPortList] = OMIT,
        state: typing.Optional[SwitchState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id_ : str
            key {switch-id}

        model_id : str
            link to switch model

        switch_id : str
            unique identifier for the switch

        attribute : typing.Optional[SwitchAttributeList]

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        host_local_agent : typing.Optional[str]
            local agent URI

        port : typing.Optional[SwitchPortList]

        state : typing.Optional[SwitchState]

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
        client.switch.post_switch(
            target="target",
            switch_id_="switch-id",
            model_id="model-id",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.post_switch(
            target,
            switch_id_,
            model_id=model_id,
            switch_id=switch_id,
            attribute=attribute,
            description=description,
            display_name=display_name,
            host_local_agent=host_local_agent,
            port=port,
            state=state,
            request_options=request_options,
        )
        return _response.data

    def delete_switch(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch.delete_switch(
            target="target",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.delete_switch(target, switch_id, request_options=request_options)
        return _response.data

    def get_switch_state(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchState:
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
        SwitchState
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch.get_switch_state(
            target="target",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.get_switch_state(target, switch_id, request_options=request_options)
        return _response.data


class AsyncSwitchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchClient
        """
        return self._raw_client

    async def get_switch_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch.get_switch_list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_list(target, request_options=request_options)
        return _response.data

    async def get_switch(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Switch:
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
        Switch
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch.get_switch(
                target="target",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch(target, switch_id, request_options=request_options)
        return _response.data

    async def post_switch(
        self,
        target: str,
        switch_id_: str,
        *,
        model_id: str,
        switch_id: str,
        attribute: typing.Optional[SwitchAttributeList] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        host_local_agent: typing.Optional[str] = OMIT,
        port: typing.Optional[SwitchPortList] = OMIT,
        state: typing.Optional[SwitchState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id_ : str
            key {switch-id}

        model_id : str
            link to switch model

        switch_id : str
            unique identifier for the switch

        attribute : typing.Optional[SwitchAttributeList]

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        host_local_agent : typing.Optional[str]
            local agent URI

        port : typing.Optional[SwitchPortList]

        state : typing.Optional[SwitchState]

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
            await client.switch.post_switch(
                target="target",
                switch_id_="switch-id",
                model_id="model-id",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_switch(
            target,
            switch_id_,
            model_id=model_id,
            switch_id=switch_id,
            attribute=attribute,
            description=description,
            display_name=display_name,
            host_local_agent=host_local_agent,
            port=port,
            state=state,
            request_options=request_options,
        )
        return _response.data

    async def delete_switch(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch.delete_switch(
                target="target",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_switch(target, switch_id, request_options=request_options)
        return _response.data

    async def get_switch_state(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchState:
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
        SwitchState
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch.get_switch_state(
                target="target",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_state(target, switch_id, request_options=request_options)
        return _response.data
