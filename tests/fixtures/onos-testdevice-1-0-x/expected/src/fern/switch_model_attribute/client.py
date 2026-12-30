

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.switch_model_attribute import SwitchModelAttribute
from ..types.switch_model_attribute_list import SwitchModelAttributeList
from .raw_client import AsyncRawSwitchModelAttributeClient, RawSwitchModelAttributeClient


OMIT = typing.cast(typing.Any, ...)


class SwitchModelAttributeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSwitchModelAttributeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSwitchModelAttributeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSwitchModelAttributeClient
        """
        return self._raw_client

    def get_switch_model_attribute_list(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModelAttributeList:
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
        SwitchModelAttributeList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_attribute.get_switch_model_attribute_list(
            target="target",
            switch_model_id="switch-model-id",
        )
        """
        _response = self._raw_client.get_switch_model_attribute_list(
            target, switch_model_id, request_options=request_options
        )
        return _response.data

    def get_switch_model_attribute(
        self,
        target: str,
        switch_model_id: str,
        attribute_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchModelAttribute:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelAttribute
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.switch_model_attribute.get_switch_model_attribute(
            target="target",
            switch_model_id="switch-model-id",
            attribute_key="attribute-key",
        )
        """
        _response = self._raw_client.get_switch_model_attribute(
            target, switch_model_id, attribute_key, request_options=request_options
        )
        return _response.data

    def post_switch_model_attribute(
        self,
        target: str,
        switch_model_id: str,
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

        switch_model_id : str
            key {switch-model-id}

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
        client.switch_model_attribute.post_switch_model_attribute(
            target="target",
            switch_model_id="switch-model-id",
            attribute_key_="attribute-key",
            attribute_key="attribute-key",
            value="value",
        )
        """
        _response = self._raw_client.post_switch_model_attribute(
            target,
            switch_model_id,
            attribute_key_,
            attribute_key=attribute_key,
            value=value,
            request_options=request_options,
        )
        return _response.data

    def delete_switch_model_attribute(
        self,
        target: str,
        switch_model_id: str,
        attribute_key: str,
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
        client.switch_model_attribute.delete_switch_model_attribute(
            target="target",
            switch_model_id="switch-model-id",
            attribute_key="attribute-key",
        )
        """
        _response = self._raw_client.delete_switch_model_attribute(
            target, switch_model_id, attribute_key, request_options=request_options
        )
        return _response.data


class AsyncSwitchModelAttributeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSwitchModelAttributeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSwitchModelAttributeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSwitchModelAttributeClient
        """
        return self._raw_client

    async def get_switch_model_attribute_list(
        self, target: str, switch_model_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SwitchModelAttributeList:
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
        SwitchModelAttributeList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_attribute.get_switch_model_attribute_list(
                target="target",
                switch_model_id="switch-model-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model_attribute_list(
            target, switch_model_id, request_options=request_options
        )
        return _response.data

    async def get_switch_model_attribute(
        self,
        target: str,
        switch_model_id: str,
        attribute_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SwitchModelAttribute:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        switch_model_id : str
            key {switch-model-id}

        attribute_key : str
            key {attribute-key}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SwitchModelAttribute
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.switch_model_attribute.get_switch_model_attribute(
                target="target",
                switch_model_id="switch-model-id",
                attribute_key="attribute-key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_switch_model_attribute(
            target, switch_model_id, attribute_key, request_options=request_options
        )
        return _response.data

    async def post_switch_model_attribute(
        self,
        target: str,
        switch_model_id: str,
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

        switch_model_id : str
            key {switch-model-id}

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
            await client.switch_model_attribute.post_switch_model_attribute(
                target="target",
                switch_model_id="switch-model-id",
                attribute_key_="attribute-key",
                attribute_key="attribute-key",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_switch_model_attribute(
            target,
            switch_model_id,
            attribute_key_,
            attribute_key=attribute_key,
            value=value,
            request_options=request_options,
        )
        return _response.data

    async def delete_switch_model_attribute(
        self,
        target: str,
        switch_model_id: str,
        attribute_key: str,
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
            await client.switch_model_attribute.delete_switch_model_attribute(
                target="target",
                switch_model_id="switch-model-id",
                attribute_key="attribute-key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_switch_model_attribute(
            target, switch_model_id, attribute_key, request_options=request_options
        )
        return _response.data
