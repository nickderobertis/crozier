

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.switch_model import SwitchModel
from ..types.switch_model_attribute_list import SwitchModelAttributeList
from ..types.switch_model_list import SwitchModelList
from ..types.switch_model_port_list import SwitchModelPortList
from .raw_client import AsyncRawSwitchModelClient, RawSwitchModelClient


OMIT = typing.cast(typing.Any, ...)


class SwitchModelClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchModelClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchModelClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchModelClient
        """
        return self._raw_client

    def get_switch_model_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModelList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model.get_switch_model_list(
            target="target",
        )
        """
        _response = self._raw_client.get_switch_model_list(target, request_options=request_options)
        return _response.data

    def get_switch_model(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModel:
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
        SwitchModel
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model.get_switch_model(
            target="target",
            switch_model_id="switch-model-id",
        )
        """
        _response = self._raw_client.get_switch_model(target, switch_model_id, request_options=request_options)
        return _response.data

    def post_switch_model(
        self,
        target: str,
        switch_model_id_: str,
        *,
        switch_model_id: str,
        attribute: typing.Optional[SwitchModelAttributeList] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        port: typing.Optional[SwitchModelPortList] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id_ : str
            key {switch-model-id}

        switch_model_id : str
            unique identifier for the switch

        attribute : typing.Optional[SwitchModelAttributeList]

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        port : typing.Optional[SwitchModelPortList]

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
        client.switch_model.post_switch_model(
            target="target",
            switch_model_id_="switch-model-id",
            switch_model_id="switch-model-id",
        )
        """
        _response = self._raw_client.post_switch_model(
            target,
            switch_model_id_,
            switch_model_id=switch_model_id,
            attribute=attribute,
            description=description,
            display_name=display_name,
            port=port,
            request_options=request_options,
        )
        return _response.data

    def delete_switch_model(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model.delete_switch_model(
            target="target",
            switch_model_id="switch-model-id",
        )
        """
        _response = self._raw_client.delete_switch_model(target, switch_model_id, request_options=request_options)
        return _response.data


class AsyncSwitchModelClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchModelClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchModelClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchModelClient
        """
        return self._raw_client

    async def get_switch_model_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModelList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model.get_switch_model_list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model_list(target, request_options=request_options)
        return _response.data

    async def get_switch_model(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModel:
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
        SwitchModel
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model.get_switch_model(
                target="target",
                switch_model_id="switch-model-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model(target, switch_model_id, request_options=request_options)
        return _response.data

    async def post_switch_model(
        self,
        target: str,
        switch_model_id_: str,
        *,
        switch_model_id: str,
        attribute: typing.Optional[SwitchModelAttributeList] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        port: typing.Optional[SwitchModelPortList] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id_ : str
            key {switch-model-id}

        switch_model_id : str
            unique identifier for the switch

        attribute : typing.Optional[SwitchModelAttributeList]

        description : typing.Optional[str]
            long description field

        display_name : typing.Optional[str]
            display name to use in GUI or CLI

        port : typing.Optional[SwitchModelPortList]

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
            await client.switch_model.post_switch_model(
                target="target",
                switch_model_id_="switch-model-id",
                switch_model_id="switch-model-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_switch_model(
            target,
            switch_model_id_,
            switch_model_id=switch_model_id,
            attribute=attribute,
            description=description,
            display_name=display_name,
            port=port,
            request_options=request_options,
        )
        return _response.data

    async def delete_switch_model(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model.delete_switch_model(
                target="target",
                switch_model_id="switch-model-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_switch_model(target, switch_model_id, request_options=request_options)
        return _response.data
