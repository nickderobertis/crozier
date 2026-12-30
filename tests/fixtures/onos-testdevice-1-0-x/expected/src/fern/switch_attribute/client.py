

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.switch_attribute import SwitchAttribute
from ..types.switch_attribute_list import SwitchAttributeList
from .raw_client import AsyncRawSwitchAttributeClient, RawSwitchAttributeClient


OMIT = typing.cast(typing.Any, ...)


class SwitchAttributeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchAttributeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchAttributeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchAttributeClient
        """
        return self._raw_client

    def get_switch_attribute_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchAttributeList:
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
        SwitchAttributeList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_attribute.get_switch_attribute_list(
            target="target",
            switch_id="switch-id",
        )
        """
        _response = self._raw_client.get_switch_attribute_list(target, switch_id, request_options=request_options)
        return _response.data

    def get_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchAttribute:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchAttribute
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_attribute.get_switch_attribute(
            target="target",
            switch_id="switch-id",
            attribute_key="attribute-key",
        )
        """
        _response = self._raw_client.get_switch_attribute(
            target, switch_id, attribute_key, request_options=request_options
        )
        return _response.data

    def post_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key_: str,
        *,
        attribute_key: str,
        value: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key_ : str
            key {attribute-key}

        attribute_key : str
            the key in a map of attributes

        value : str
            the value of attribute-key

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
        client.switch_attribute.post_switch_attribute(
            target="target",
            switch_id="switch-id",
            attribute_key_="attribute-key",
            attribute_key="attribute-key",
            value="value",
        )
        """
        _response = self._raw_client.post_switch_attribute(
            target, switch_id, attribute_key_, attribute_key=attribute_key, value=value, request_options=request_options
        )
        return _response.data

    def delete_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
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

        attribute_key : str
            key {attribute-key}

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
        client.switch_attribute.delete_switch_attribute(
            target="target",
            switch_id="switch-id",
            attribute_key="attribute-key",
        )
        """
        _response = self._raw_client.delete_switch_attribute(
            target, switch_id, attribute_key, request_options=request_options
        )
        return _response.data


class AsyncSwitchAttributeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchAttributeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchAttributeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchAttributeClient
        """
        return self._raw_client

    async def get_switch_attribute_list(
        self, target: str, switch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchAttributeList:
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
        SwitchAttributeList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_attribute.get_switch_attribute_list(
                target="target",
                switch_id="switch-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_attribute_list(target, switch_id, request_options=request_options)
        return _response.data

    async def get_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchAttribute:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchAttribute
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_attribute.get_switch_attribute(
                target="target",
                switch_id="switch-id",
                attribute_key="attribute-key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_attribute(
            target, switch_id, attribute_key, request_options=request_options
        )
        return _response.data

    async def post_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key_: str,
        *,
        attribute_key: str,
        value: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_id : str
            key {switch-id}

        attribute_key_ : str
            key {attribute-key}

        attribute_key : str
            the key in a map of attributes

        value : str
            the value of attribute-key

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
            await client.switch_attribute.post_switch_attribute(
                target="target",
                switch_id="switch-id",
                attribute_key_="attribute-key",
                attribute_key="attribute-key",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_switch_attribute(
            target, switch_id, attribute_key_, attribute_key=attribute_key, value=value, request_options=request_options
        )
        return _response.data

    async def delete_switch_attribute(
        self,
        target: str,
        switch_id: str,
        attribute_key: str,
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

        attribute_key : str
            key {attribute-key}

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
            await client.switch_attribute.delete_switch_attribute(
                target="target",
                switch_id="switch-id",
                attribute_key="attribute-key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_switch_attribute(
            target, switch_id, attribute_key, request_options=request_options
        )
        return _response.data
