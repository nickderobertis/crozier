

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.feature_flags_snapshot import FeatureFlagsSnapshot
from ..types.focus import Focus
from ..types.focus_audience import FocusAudience
from ..types.focus_workflow import FocusWorkflow
from .raw_client import AsyncRawFocusFlagsClient, RawFocusFlagsClient
from .types.post_api_feature_flags_overrides_request_value import PostApiFeatureFlagsOverridesRequestValue


OMIT = typing.cast(typing.Any, ...)


class FocusFlagsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFocusFlagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFocusFlagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFocusFlagsClient
        """
        return self._raw_client

    def read_focus_state_audience_goals(self, *, request_options: typing.Optional[RequestOptions] = None) -> Focus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Focus
            Current focus.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.focus_flags.read_focus_state_audience_goals()
        """
        _response = self._raw_client.read_focus_state_audience_goals(request_options=request_options)
        return _response.data

    def write_focus_state(
        self,
        *,
        audience: FocusAudience,
        monitor: typing.Optional[bool] = OMIT,
        cleanup: typing.Optional[bool] = OMIT,
        minimal: typing.Optional[bool] = OMIT,
        accessibility: typing.Optional[bool] = OMIT,
        workflow: typing.Optional[FocusWorkflow] = OMIT,
        child_age_band: typing.Optional[str] = OMIT,
        ai_configured: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        audience : FocusAudience

        monitor : typing.Optional[bool]

        cleanup : typing.Optional[bool]

        minimal : typing.Optional[bool]
            Mutually exclusive with `monitor` and `cleanup`.

        accessibility : typing.Optional[bool]
            Modifier — combines with any primary goal.

        workflow : typing.Optional[FocusWorkflow]
            Inferred from audience + goals when omitted on write, collapsing to
            `custom` where the answer is ambiguous. `other_handoff` is what
            unlocks audit-bundle export.

        child_age_band : typing.Optional[str]
            Guardian-only age band. Empty string or null clears it.

        ai_configured : typing.Optional[bool]
            Derived from `ai_provider`. Read-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, FocusAudience

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.focus_flags.write_focus_state(
            audience=FocusAudience.SELF,
        )
        """
        _response = self._raw_client.write_focus_state(
            audience=audience,
            monitor=monitor,
            cleanup=cleanup,
            minimal=minimal,
            accessibility=accessibility,
            workflow=workflow,
            child_age_band=child_age_band,
            ai_configured=ai_configured,
            request_options=request_options,
        )
        return _response.data

    def resolved_feature_flags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeatureFlagsSnapshot:
        """
        Returns the resolved value of every flag the current build knows about.
        Resolution order is: hard default → audience → goals → accessibility →
        runtime checks (Tauri, dependencies) → user override.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeatureFlagsSnapshot
            Resolved flag map.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.focus_flags.resolved_feature_flags()
        """
        _response = self._raw_client.resolved_feature_flags(request_options=request_options)
        return _response.data

    def bulk_set_feature_flag_overrides(
        self,
        *,
        request: typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.focus_flags import PostApiFeatureFlagsOverridesRequestValue

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.focus_flags.bulk_set_feature_flag_overrides(
            request={
                "flag.detail.timeline.wayback_rows": PostApiFeatureFlagsOverridesRequestValue.OFF,
                "flag.appgrid.filter.risk_buttons": PostApiFeatureFlagsOverridesRequestValue.COLLAPSED,
            },
        )
        """
        _response = self._raw_client.bulk_set_feature_flag_overrides(request=request, request_options=request_options)
        return _response.data

    def clear_every_override(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.focus_flags.clear_every_override()
        """
        _response = self._raw_client.clear_every_override(request_options=request_options)
        return _response.data

    def clear_one_feature_flag_override(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key : str
            The flag key, URL-encoded (e.g. `flag.detail.timeline.wayback_rows`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.focus_flags.clear_one_feature_flag_override(
            key="key",
        )
        """
        _response = self._raw_client.clear_one_feature_flag_override(key, request_options=request_options)
        return _response.data


class AsyncFocusFlagsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFocusFlagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFocusFlagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFocusFlagsClient
        """
        return self._raw_client

    async def read_focus_state_audience_goals(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Focus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Focus
            Current focus.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.focus_flags.read_focus_state_audience_goals()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_focus_state_audience_goals(request_options=request_options)
        return _response.data

    async def write_focus_state(
        self,
        *,
        audience: FocusAudience,
        monitor: typing.Optional[bool] = OMIT,
        cleanup: typing.Optional[bool] = OMIT,
        minimal: typing.Optional[bool] = OMIT,
        accessibility: typing.Optional[bool] = OMIT,
        workflow: typing.Optional[FocusWorkflow] = OMIT,
        child_age_band: typing.Optional[str] = OMIT,
        ai_configured: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        audience : FocusAudience

        monitor : typing.Optional[bool]

        cleanup : typing.Optional[bool]

        minimal : typing.Optional[bool]
            Mutually exclusive with `monitor` and `cleanup`.

        accessibility : typing.Optional[bool]
            Modifier — combines with any primary goal.

        workflow : typing.Optional[FocusWorkflow]
            Inferred from audience + goals when omitted on write, collapsing to
            `custom` where the answer is ambiguous. `other_handoff` is what
            unlocks audit-bundle export.

        child_age_band : typing.Optional[str]
            Guardian-only age band. Empty string or null clears it.

        ai_configured : typing.Optional[bool]
            Derived from `ai_provider`. Read-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FocusAudience

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.focus_flags.write_focus_state(
                audience=FocusAudience.SELF,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_focus_state(
            audience=audience,
            monitor=monitor,
            cleanup=cleanup,
            minimal=minimal,
            accessibility=accessibility,
            workflow=workflow,
            child_age_band=child_age_band,
            ai_configured=ai_configured,
            request_options=request_options,
        )
        return _response.data

    async def resolved_feature_flags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeatureFlagsSnapshot:
        """
        Returns the resolved value of every flag the current build knows about.
        Resolution order is: hard default → audience → goals → accessibility →
        runtime checks (Tauri, dependencies) → user override.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeatureFlagsSnapshot
            Resolved flag map.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.focus_flags.resolved_feature_flags()


        asyncio.run(main())
        """
        _response = await self._raw_client.resolved_feature_flags(request_options=request_options)
        return _response.data

    async def bulk_set_feature_flag_overrides(
        self,
        *,
        request: typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.focus_flags import PostApiFeatureFlagsOverridesRequestValue

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.focus_flags.bulk_set_feature_flag_overrides(
                request={
                    "flag.detail.timeline.wayback_rows": PostApiFeatureFlagsOverridesRequestValue.OFF,
                    "flag.appgrid.filter.risk_buttons": PostApiFeatureFlagsOverridesRequestValue.COLLAPSED,
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_set_feature_flag_overrides(
            request=request, request_options=request_options
        )
        return _response.data

    async def clear_every_override(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.focus_flags.clear_every_override()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_every_override(request_options=request_options)
        return _response.data

    async def clear_one_feature_flag_override(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key : str
            The flag key, URL-encoded (e.g. `flag.detail.timeline.wayback_rows`).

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.focus_flags.clear_one_feature_flag_override(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_one_feature_flag_override(key, request_options=request_options)
        return _response.data
