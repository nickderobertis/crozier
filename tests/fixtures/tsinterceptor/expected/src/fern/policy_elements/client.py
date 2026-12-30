

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPolicyElementsClient, RawPolicyElementsClient
from .types.get_policy_elements_request_element_type import GetPolicyElementsRequestElementType
from .types.post_policy_elements_request_element_type import PostPolicyElementsRequestElementType


OMIT = typing.cast(typing.Any, ...)


class PolicyElementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPolicyElementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPolicyElementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPolicyElementsClient
        """
        return self._raw_client

    def list_policy_elements_conditions_actions(
        self,
        *,
        element_type: typing.Optional[GetPolicyElementsRequestElementType] = None,
        enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        element_type : typing.Optional[GetPolicyElementsRequestElementType]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            policyElements payload with registry metadata

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_elements.list_policy_elements_conditions_actions()
        """
        _response = self._raw_client.list_policy_elements_conditions_actions(
            element_type=element_type, enabled=enabled, request_options=request_options
        )
        return _response.data

    def create_policy_element(
        self,
        *,
        class_name: str,
        element_type: PostPolicyElementsRequestElementType,
        config: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        class_name : str

        element_type : PostPolicyElementsRequestElementType

        config : typing.Optional[typing.Any]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern.policy_elements import PostPolicyElementsRequestElementType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_elements.create_policy_element(
            class_name="className",
            element_type=PostPolicyElementsRequestElementType.FILTER,
        )
        """
        _response = self._raw_client.create_policy_element(
            class_name=class_name,
            element_type=element_type,
            config=config,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    def get_policy_element(
        self, config_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_elements.get_policy_element(
            config_id=1,
        )
        """
        _response = self._raw_client.get_policy_element(config_id, request_options=request_options)
        return _response.data

    def update_policy_element_config_enabled(
        self,
        config_id: int,
        *,
        config: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        config : typing.Optional[typing.Any]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_elements.update_policy_element_config_enabled(
            config_id=1,
        )
        """
        _response = self._raw_client.update_policy_element_config_enabled(
            config_id, config=config, enabled=enabled, request_options=request_options
        )
        return _response.data

    def delete_policy_element(self, config_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        config_id : int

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
        client.policy_elements.delete_policy_element(
            config_id=1,
        )
        """
        _response = self._raw_client.delete_policy_element(config_id, request_options=request_options)
        return _response.data

    def validate_element_config_json(
        self,
        config_id: int,
        *,
        config: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        config : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            validation payload (isValid, errors)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_elements.validate_element_config_json(
            config_id=1,
        )
        """
        _response = self._raw_client.validate_element_config_json(
            config_id, config=config, request_options=request_options
        )
        return _response.data

    def validate_runtime_params_for_element(
        self, config_id: int, *, params: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        params : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_elements.validate_runtime_params_for_element(
            config_id=1,
            params={"key": "value"},
        )
        """
        _response = self._raw_client.validate_runtime_params_for_element(
            config_id, params=params, request_options=request_options
        )
        return _response.data


class AsyncPolicyElementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPolicyElementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPolicyElementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPolicyElementsClient
        """
        return self._raw_client

    async def list_policy_elements_conditions_actions(
        self,
        *,
        element_type: typing.Optional[GetPolicyElementsRequestElementType] = None,
        enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        element_type : typing.Optional[GetPolicyElementsRequestElementType]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            policyElements payload with registry metadata

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_elements.list_policy_elements_conditions_actions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_policy_elements_conditions_actions(
            element_type=element_type, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def create_policy_element(
        self,
        *,
        class_name: str,
        element_type: PostPolicyElementsRequestElementType,
        config: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        class_name : str

        element_type : PostPolicyElementsRequestElementType

        config : typing.Optional[typing.Any]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern.policy_elements import PostPolicyElementsRequestElementType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_elements.create_policy_element(
                class_name="className",
                element_type=PostPolicyElementsRequestElementType.FILTER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_policy_element(
            class_name=class_name,
            element_type=element_type,
            config=config,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    async def get_policy_element(
        self, config_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_elements.get_policy_element(
                config_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_policy_element(config_id, request_options=request_options)
        return _response.data

    async def update_policy_element_config_enabled(
        self,
        config_id: int,
        *,
        config: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        config : typing.Optional[typing.Any]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_elements.update_policy_element_config_enabled(
                config_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_policy_element_config_enabled(
            config_id, config=config, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def delete_policy_element(
        self, config_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        config_id : int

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
            await client.policy_elements.delete_policy_element(
                config_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_policy_element(config_id, request_options=request_options)
        return _response.data

    async def validate_element_config_json(
        self,
        config_id: int,
        *,
        config: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        config : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            validation payload (isValid, errors)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_elements.validate_element_config_json(
                config_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_element_config_json(
            config_id, config=config, request_options=request_options
        )
        return _response.data

    async def validate_runtime_params_for_element(
        self, config_id: int, *, params: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : int

        params : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_elements.validate_runtime_params_for_element(
                config_id=1,
                params={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_runtime_params_for_element(
            config_id, params=params, request_options=request_options
        )
        return _response.data
