

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawVerdictsClient, RawVerdictsClient
from .types.get_api_verdicts_response import GetApiVerdictsResponse
from .types.post_api_verdicts_request_verdict import PostApiVerdictsRequestVerdict
from .types.post_api_verdicts_response import PostApiVerdictsResponse


OMIT = typing.cast(typing.Any, ...)


class VerdictsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVerdictsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVerdictsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVerdictsClient
        """
        return self._raw_client

    def list_verdicts(
        self, *, app_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiVerdictsResponse:
        """
        Parameters
        ----------
        app_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiVerdictsResponse
            Verdict list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.verdicts.list_verdicts()
        """
        _response = self._raw_client.list_verdicts(app_id=app_id, request_options=request_options)
        return _response.data

    def set_or_update_a_verdict_for_an_app(
        self,
        *,
        app_id: str,
        verdict: PostApiVerdictsRequestVerdict,
        rationale: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiVerdictsResponse:
        """
        Parameters
        ----------
        app_id : str

        verdict : PostApiVerdictsRequestVerdict

        rationale : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiVerdictsResponse
            Verdict written.

        Examples
        --------
        from fern.verdicts import PostApiVerdictsRequestVerdict

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.verdicts.set_or_update_a_verdict_for_an_app(
            app_id="324684580",
            verdict=PostApiVerdictsRequestVerdict.SAFE,
        )
        """
        _response = self._raw_client.set_or_update_a_verdict_for_an_app(
            app_id=app_id, verdict=verdict, rationale=rationale, request_options=request_options
        )
        return _response.data

    def clear_a_verdict_for_an_app(
        self, *, app_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_id : str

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
        client.verdicts.clear_a_verdict_for_an_app(
            app_id="appId",
        )
        """
        _response = self._raw_client.clear_a_verdict_for_an_app(app_id=app_id, request_options=request_options)
        return _response.data


class AsyncVerdictsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVerdictsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVerdictsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVerdictsClient
        """
        return self._raw_client

    async def list_verdicts(
        self, *, app_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiVerdictsResponse:
        """
        Parameters
        ----------
        app_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiVerdictsResponse
            Verdict list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.verdicts.list_verdicts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_verdicts(app_id=app_id, request_options=request_options)
        return _response.data

    async def set_or_update_a_verdict_for_an_app(
        self,
        *,
        app_id: str,
        verdict: PostApiVerdictsRequestVerdict,
        rationale: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiVerdictsResponse:
        """
        Parameters
        ----------
        app_id : str

        verdict : PostApiVerdictsRequestVerdict

        rationale : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiVerdictsResponse
            Verdict written.

        Examples
        --------
        import asyncio

        from fern.verdicts import PostApiVerdictsRequestVerdict

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.verdicts.set_or_update_a_verdict_for_an_app(
                app_id="324684580",
                verdict=PostApiVerdictsRequestVerdict.SAFE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_or_update_a_verdict_for_an_app(
            app_id=app_id, verdict=verdict, rationale=rationale, request_options=request_options
        )
        return _response.data

    async def clear_a_verdict_for_an_app(
        self, *, app_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_id : str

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
            await client.verdicts.clear_a_verdict_for_an_app(
                app_id="appId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_a_verdict_for_an_app(app_id=app_id, request_options=request_options)
        return _response.data
