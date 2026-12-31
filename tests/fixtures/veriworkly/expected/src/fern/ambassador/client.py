

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ambassador_application_response import AmbassadorApplicationResponse
from ..types.ambassador_status_response import AmbassadorStatusResponse
from .raw_client import AsyncRawAmbassadorClient, RawAmbassadorClient


OMIT = typing.cast(typing.Any, ...)


class AmbassadorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAmbassadorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAmbassadorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAmbassadorClient
        """
        return self._raw_client

    def get_ambassador_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AmbassadorStatusResponse:
        """
        Returns the caller's current ambassador application status. This is intentionally a small
        surface today — application intake and status are the only things live. There is no
        points/rewards/redemption API yet; that system has not been built.

        Gated behind a feature flag (`config.growth.ambassadorProgramEnabled`) that defaults off in
        production until explicitly enabled — every route in this group returns `503` while the flag
        is off. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AmbassadorStatusResponse
            Status fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ambassador.get_ambassador_status()
        """
        _response = self._raw_client.get_ambassador_status(request_options=request_options)
        return _response.data

    def apply_for_ambassador(
        self,
        *,
        college_name: str,
        graduation_year: str,
        why_join: str,
        superpower: str,
        fun_fact: str,
        vibe_check: typing.Optional[str] = OMIT,
        social_handle: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AmbassadorApplicationResponse:
        """
        Submits (or resubmits, once previously rejected) a campus ambassador application. Rejects a
        duplicate application from a user who already has one pending review, and rejects existing
        ambassadors from re-applying. `graduationYear` is validated as a real 4-digit year on both the
        client and the server. Session-authenticated only.

        Parameters
        ----------
        college_name : str

        graduation_year : str
            A real 4-digit year, validated both client- and server-side.

        why_join : str

        superpower : str

        fun_fact : str

        vibe_check : typing.Optional[str]

        social_handle : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AmbassadorApplicationResponse
            Application submitted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ambassador.apply_for_ambassador(
            college_name="State University",
            graduation_year="2027",
            why_join="I want to help students discover VeriWorkly and build better resumes.",
            superpower="I can explain anything in under a minute.",
            fun_fact="I've organized three hackathons on campus.",
        )
        """
        _response = self._raw_client.apply_for_ambassador(
            college_name=college_name,
            graduation_year=graduation_year,
            why_join=why_join,
            superpower=superpower,
            fun_fact=fun_fact,
            vibe_check=vibe_check,
            social_handle=social_handle,
            request_options=request_options,
        )
        return _response.data


class AsyncAmbassadorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAmbassadorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAmbassadorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAmbassadorClient
        """
        return self._raw_client

    async def get_ambassador_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AmbassadorStatusResponse:
        """
        Returns the caller's current ambassador application status. This is intentionally a small
        surface today — application intake and status are the only things live. There is no
        points/rewards/redemption API yet; that system has not been built.

        Gated behind a feature flag (`config.growth.ambassadorProgramEnabled`) that defaults off in
        production until explicitly enabled — every route in this group returns `503` while the flag
        is off. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AmbassadorStatusResponse
            Status fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ambassador.get_ambassador_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ambassador_status(request_options=request_options)
        return _response.data

    async def apply_for_ambassador(
        self,
        *,
        college_name: str,
        graduation_year: str,
        why_join: str,
        superpower: str,
        fun_fact: str,
        vibe_check: typing.Optional[str] = OMIT,
        social_handle: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AmbassadorApplicationResponse:
        """
        Submits (or resubmits, once previously rejected) a campus ambassador application. Rejects a
        duplicate application from a user who already has one pending review, and rejects existing
        ambassadors from re-applying. `graduationYear` is validated as a real 4-digit year on both the
        client and the server. Session-authenticated only.

        Parameters
        ----------
        college_name : str

        graduation_year : str
            A real 4-digit year, validated both client- and server-side.

        why_join : str

        superpower : str

        fun_fact : str

        vibe_check : typing.Optional[str]

        social_handle : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AmbassadorApplicationResponse
            Application submitted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ambassador.apply_for_ambassador(
                college_name="State University",
                graduation_year="2027",
                why_join="I want to help students discover VeriWorkly and build better resumes.",
                superpower="I can explain anything in under a minute.",
                fun_fact="I've organized three hackathons on campus.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_for_ambassador(
            college_name=college_name,
            graduation_year=graduation_year,
            why_join=why_join,
            superpower=superpower,
            fun_fact=fun_fact,
            vibe_check=vibe_check,
            social_handle=social_handle,
            request_options=request_options,
        )
        return _response.data
