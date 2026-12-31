

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.profile_import_quota_response import ProfileImportQuotaResponse
from ..types.profile_import_response import ProfileImportResponse
from .raw_client import AsyncRawProfileImportClient, RawProfileImportClient


OMIT = typing.cast(typing.Any, ...)


class ProfileImportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileImportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileImportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileImportClient
        """
        return self._raw_client

    def get_import_quota(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProfileImportQuotaResponse:
        """
        Returns the caller's current GitHub and LinkedIn import quota status in one call.

        - **GitHub import** is a real GitHub OAuth-backed integration (up to 30 of the account's most
          recently updated repositories, deterministically mapped to skills by repository language —
          no AI is involved). Free users get 1 import/day and may only import their own OAuth-connected
          GitHub account. Paid users (any active AI Credits or Portfolio Pro/Bundle plan) may import
          any public GitHub username, but are still capped at a hidden 50 imports/day — this protects
          the single shared `config.github.token` request budget used by every paid import and the
          GitHub sync cron job from being exhausted by one account.
        - **LinkedIn import** is not a LinkedIn API integration — it's an AI parse of raw text the
          user pastes in (copied profile text, or text extracted from an exported PDF). Free users get
          1 import/month; paid users get unlimited imports.

        Both import types share a single `replaceMaster` request flag and always create a brand-new
        RESUME document from the imported data, in addition to optionally overwriting the master
        profile.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileImportQuotaResponse
            Quota status fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile_import.get_import_quota()
        """
        _response = self._raw_client.get_import_quota(request_options=request_options)
        return _response.data

    def import_github(
        self,
        *,
        username_or_url: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileImportResponse:
        """
        Imports a GitHub profile and repositories directly via the GitHub REST API (no AI parsing) and
        creates a new RESUME document from the result. Free users can only import their own
        OAuth-connected GitHub account (`usernameOrUrl` is ignored in that case); paid users may import
        any public username, subject to the hidden 50/day shared-token cap described on
        `GET /profiles/import/quota`.

        Parameters
        ----------
        username_or_url : str
            A GitHub username or profile URL. Free users may only import their own OAuth-connected
            account (this value is ignored server-side and the caller's authenticated GitHub login is
            used instead); paid users may import any public username.

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileImportResponse
            GitHub profile imported successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile_import.import_github(
            username_or_url="octocat",
            replace_master=False,
        )
        """
        _response = self._raw_client.import_github(
            username_or_url=username_or_url, replace_master=replace_master, request_options=request_options
        )
        return _response.data

    def import_linkedin(
        self,
        *,
        profile_text: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileImportResponse:
        """
        Parses raw copy-pasted LinkedIn profile text (or text extracted from an exported PDF) using AI
        and creates a new RESUME document from the result. This is an AI-parsed paste, not a LinkedIn
        API integration. Free users get 1 import/month; paid users (AI Credits or Portfolio Pro/Bundle)
        get unlimited imports.

        Parameters
        ----------
        profile_text : str
            Raw copy-pasted text from a LinkedIn profile export or PDF (parsed by AI, not fetched via any LinkedIn API).

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileImportResponse
            LinkedIn profile imported successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile_import.import_linkedin(
            profile_text="Jane Doe\nSoftware Engineer at VeriWorkly\n...",
            replace_master=False,
        )
        """
        _response = self._raw_client.import_linkedin(
            profile_text=profile_text, replace_master=replace_master, request_options=request_options
        )
        return _response.data


class AsyncProfileImportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileImportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileImportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileImportClient
        """
        return self._raw_client

    async def get_import_quota(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProfileImportQuotaResponse:
        """
        Returns the caller's current GitHub and LinkedIn import quota status in one call.

        - **GitHub import** is a real GitHub OAuth-backed integration (up to 30 of the account's most
          recently updated repositories, deterministically mapped to skills by repository language —
          no AI is involved). Free users get 1 import/day and may only import their own OAuth-connected
          GitHub account. Paid users (any active AI Credits or Portfolio Pro/Bundle plan) may import
          any public GitHub username, but are still capped at a hidden 50 imports/day — this protects
          the single shared `config.github.token` request budget used by every paid import and the
          GitHub sync cron job from being exhausted by one account.
        - **LinkedIn import** is not a LinkedIn API integration — it's an AI parse of raw text the
          user pastes in (copied profile text, or text extracted from an exported PDF). Free users get
          1 import/month; paid users get unlimited imports.

        Both import types share a single `replaceMaster` request flag and always create a brand-new
        RESUME document from the imported data, in addition to optionally overwriting the master
        profile.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileImportQuotaResponse
            Quota status fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_import.get_import_quota()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_import_quota(request_options=request_options)
        return _response.data

    async def import_github(
        self,
        *,
        username_or_url: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileImportResponse:
        """
        Imports a GitHub profile and repositories directly via the GitHub REST API (no AI parsing) and
        creates a new RESUME document from the result. Free users can only import their own
        OAuth-connected GitHub account (`usernameOrUrl` is ignored in that case); paid users may import
        any public username, subject to the hidden 50/day shared-token cap described on
        `GET /profiles/import/quota`.

        Parameters
        ----------
        username_or_url : str
            A GitHub username or profile URL. Free users may only import their own OAuth-connected
            account (this value is ignored server-side and the caller's authenticated GitHub login is
            used instead); paid users may import any public username.

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileImportResponse
            GitHub profile imported successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_import.import_github(
                username_or_url="octocat",
                replace_master=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_github(
            username_or_url=username_or_url, replace_master=replace_master, request_options=request_options
        )
        return _response.data

    async def import_linkedin(
        self,
        *,
        profile_text: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileImportResponse:
        """
        Parses raw copy-pasted LinkedIn profile text (or text extracted from an exported PDF) using AI
        and creates a new RESUME document from the result. This is an AI-parsed paste, not a LinkedIn
        API integration. Free users get 1 import/month; paid users (AI Credits or Portfolio Pro/Bundle)
        get unlimited imports.

        Parameters
        ----------
        profile_text : str
            Raw copy-pasted text from a LinkedIn profile export or PDF (parsed by AI, not fetched via any LinkedIn API).

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileImportResponse
            LinkedIn profile imported successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_import.import_linkedin(
                profile_text="Jane Doe\nSoftware Engineer at VeriWorkly\n...",
                replace_master=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_linkedin(
            profile_text=profile_text, replace_master=replace_master, request_options=request_options
        )
        return _response.data
