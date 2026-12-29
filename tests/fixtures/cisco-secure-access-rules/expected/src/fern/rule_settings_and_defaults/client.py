

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.setting_name import SettingName
from ..types.setting_response import SettingResponse
from ..types.setting_types_response import SettingTypesResponse
from ..types.setting_value import SettingValue
from ..types.settings_request import SettingsRequest
from ..types.settings_response import SettingsResponse
from ..types.settings_response_object import SettingsResponseObject
from .raw_client import AsyncRawRuleSettingsAndDefaultsClient, RawRuleSettingsAndDefaultsClient


OMIT = typing.cast(typing.Any, ...)


class RuleSettingsAndDefaultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRuleSettingsAndDefaultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRuleSettingsAndDefaultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRuleSettingsAndDefaultsClient
        """
        return self._raw_client

    def get_policy_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettingsResponse:
        """
        Get the global policy settings and rule defaults for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.rule_settings_and_defaults.get_policy_settings()
        """
        _response = self._raw_client.get_policy_settings(request_options=request_options)
        return _response.data

    def put_policy_settings(
        self, *, request: SettingsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingResponse:
        """
        Update the rule defaults and global policy settings.

        Parameters
        ----------
        request : SettingsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingResponse
            OK

        Examples
        --------
        from fern import FernApi, SettingName, SettingsRequestInner

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.rule_settings_and_defaults.put_policy_settings(
            request=[
                SettingsRequestInner(
                    setting_name=SettingName.SSE_DECRYPTION_LOG_PRIVATE,
                    setting_value=True,
                )
            ],
        )
        """
        _response = self._raw_client.put_policy_settings(request=request, request_options=request_options)
        return _response.data

    def get_policy_setting(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsResponseObject:
        """
        Get the policy setting identified by the setting name.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsResponseObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.rule_settings_and_defaults.get_policy_setting(
            setting_name="sse.decryption.logPrivate",
        )
        """
        _response = self._raw_client.get_policy_setting(setting_name, request_options=request_options)
        return _response.data

    def put_policy_setting(
        self,
        setting_name_path_param: str,
        *,
        setting_name: typing.Optional[SettingName] = OMIT,
        setting_value: typing.Optional[SettingValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettingsResponseObject:
        """
        Update the policy setting.

        Parameters
        ----------
        setting_name_path_param : str
            The name of the global setting on the policy.

        setting_name : typing.Optional[SettingName]

        setting_value : typing.Optional[SettingValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsResponseObject
            OK

        Examples
        --------
        from fern import FernApi, SettingName

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.rule_settings_and_defaults.put_policy_setting(
            setting_name_path_param="sse.decryption.logPrivate",
            setting_name=SettingName.SSE_DECRYPTION_LOG_PRIVATE,
            setting_value=True,
        )
        """
        _response = self._raw_client.put_policy_setting(
            setting_name_path_param,
            setting_name=setting_name,
            setting_value=setting_value,
            request_options=request_options,
        )
        return _response.data

    def get_policy_setting_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingTypesResponse:
        """
        List the policy setting types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingTypesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.rule_settings_and_defaults.get_policy_setting_types()
        """
        _response = self._raw_client.get_policy_setting_types(request_options=request_options)
        return _response.data

    def get_setting_types_by_name(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingTypesResponse:
        """
        Get the type of the policy setting.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingTypesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.rule_settings_and_defaults.get_setting_types_by_name(
            setting_name="sse.decryption.logPrivate",
        )
        """
        _response = self._raw_client.get_setting_types_by_name(setting_name, request_options=request_options)
        return _response.data


class AsyncRuleSettingsAndDefaultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRuleSettingsAndDefaultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRuleSettingsAndDefaultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRuleSettingsAndDefaultsClient
        """
        return self._raw_client

    async def get_policy_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettingsResponse:
        """
        Get the global policy settings and rule defaults for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.rule_settings_and_defaults.get_policy_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_policy_settings(request_options=request_options)
        return _response.data

    async def put_policy_settings(
        self, *, request: SettingsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingResponse:
        """
        Update the rule defaults and global policy settings.

        Parameters
        ----------
        request : SettingsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SettingName, SettingsRequestInner

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.rule_settings_and_defaults.put_policy_settings(
                request=[
                    SettingsRequestInner(
                        setting_name=SettingName.SSE_DECRYPTION_LOG_PRIVATE,
                        setting_value=True,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_policy_settings(request=request, request_options=request_options)
        return _response.data

    async def get_policy_setting(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsResponseObject:
        """
        Get the policy setting identified by the setting name.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsResponseObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.rule_settings_and_defaults.get_policy_setting(
                setting_name="sse.decryption.logPrivate",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_policy_setting(setting_name, request_options=request_options)
        return _response.data

    async def put_policy_setting(
        self,
        setting_name_path_param: str,
        *,
        setting_name: typing.Optional[SettingName] = OMIT,
        setting_value: typing.Optional[SettingValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettingsResponseObject:
        """
        Update the policy setting.

        Parameters
        ----------
        setting_name_path_param : str
            The name of the global setting on the policy.

        setting_name : typing.Optional[SettingName]

        setting_value : typing.Optional[SettingValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsResponseObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SettingName

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.rule_settings_and_defaults.put_policy_setting(
                setting_name_path_param="sse.decryption.logPrivate",
                setting_name=SettingName.SSE_DECRYPTION_LOG_PRIVATE,
                setting_value=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_policy_setting(
            setting_name_path_param,
            setting_name=setting_name,
            setting_value=setting_value,
            request_options=request_options,
        )
        return _response.data

    async def get_policy_setting_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingTypesResponse:
        """
        List the policy setting types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingTypesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.rule_settings_and_defaults.get_policy_setting_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_policy_setting_types(request_options=request_options)
        return _response.data

    async def get_setting_types_by_name(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingTypesResponse:
        """
        Get the type of the policy setting.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingTypesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.rule_settings_and_defaults.get_setting_types_by_name(
                setting_name="sse.decryption.logPrivate",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_setting_types_by_name(setting_name, request_options=request_options)
        return _response.data
