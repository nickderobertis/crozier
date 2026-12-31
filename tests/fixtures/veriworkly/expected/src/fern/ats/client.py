

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ats_analyze_response import AtsAnalyzeResponse
from ..types.ats_check_response import AtsCheckResponse
from ..types.ats_convert_resume_response import AtsConvertResumeResponse
from ..types.ats_extract_response import AtsExtractResponse
from ..types.ats_layout_signals import AtsLayoutSignals
from ..types.ats_quota_response import AtsQuotaResponse
from .raw_client import AsyncRawAtsClient, RawAtsClient
from .types.ats_analyze_request_resume import AtsAnalyzeRequestResume
from .types.ats_check_request_resume import AtsCheckRequestResume


OMIT = typing.cast(typing.Any, ...)


class AtsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAtsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAtsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAtsClient
        """
        return self._raw_client

    def get_ats_quota(self, *, request_options: typing.Optional[RequestOptions] = None) -> AtsQuotaResponse:
        """
        Returns the caller's current ATS scan quota status. This endpoint works for anonymous
        callers too (quota is keyed by a hashed IP when unauthenticated).

        There is a single shared scan-quota bucket for both the deterministic `/ats/check` scan and
        the AI-powered `/ats/analyze` deep analysis — they are **not** two separate quotas. Limits:

        - Anonymous: 1 scan / 48 hours
        - Free logged-in: 2 scans / 24 hours
        - Subscriber (active AI Credits or Bundle plan): 300 scans / billing period

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsQuotaResponse
            Quota fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ats.get_ats_quota()
        """
        _response = self._raw_client.get_ats_quota(request_options=request_options)
        return _response.data

    def extract_ats_resume_text(
        self, *, resume: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsExtractResponse:
        """
        Extracts plain text from an uploaded resume file (PDF, DOCX, TXT, Markdown, or JSON, max 5MB)
        for use as the `resume` field on `/ats/check` or `/ats/analyze`. Does not consume ATS scan
        quota — only the check/analyze endpoints do.

        Parameters
        ----------
        resume : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsExtractResponse
            Text extracted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ats.extract_ats_resume_text()
        """
        _response = self._raw_client.extract_ats_resume_text(resume=resume, request_options=request_options)
        return _response.data

    def check_ats_resume(
        self,
        *,
        resume: AtsCheckRequestResume,
        job_description: typing.Optional[str] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsCheckResponse:
        """
        Runs the free, rule-based ATS readiness scan — no AI call is made. Works for anonymous
        callers. Consumes one unit from the shared ATS scan quota (see `GET /ats/quota`).

        Parameters
        ----------
        resume : AtsCheckRequestResume
            Resume text, or a JSON Resume-shaped object. Either is accepted.

        job_description : typing.Optional[str]
            Optional plain-text job description to compute a jobMatchScore against.

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCheckResponse
            Scan completed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ats.check_ats_resume(
            resume="Jane Doe\nSoftware Engineer\n...",
            job_description="We are looking for a Software Engineer with React experience...",
        )
        """
        _response = self._raw_client.check_ats_resume(
            resume=resume, job_description=job_description, layout=layout, request_options=request_options
        )
        return _response.data

    def analyze_ats_resume(
        self,
        *,
        resume: AtsAnalyzeRequestResume,
        request_id: str,
        job_description: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        fetch_job_url: typing.Optional[bool] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsAnalyzeResponse:
        """
        Runs the deterministic scan plus an AI deep-analysis pass on top of it (explanation, missing
        evidence, keyword opportunities, prioritized fixes). Requires authentication. Consumes one
        unit from the same shared ATS scan quota as `/ats/check` — this is not a second, separate
        quota. Requires the `ai:write` API key scope when called with an API key.

        Optionally fetches a job description from a URL instead of requiring pasted text
        (`fetchJobUrl: true` + `jobUrl`). The fetch is SSRF-hardened: HTTPS-only on the standard port,
        rejects localhost/private/link-local addresses, resolves DNS once and pins that IP for the
        whole request (including redirects), and caps redirects to 3, response size to 2MB, and the
        request timeout to 8 seconds.

        Parameters
        ----------
        resume : AtsAnalyzeRequestResume

        request_id : str
            Client-generated idempotency key for the underlying AI credit reservation.

        job_description : typing.Optional[str]

        job_url : typing.Optional[str]
            Required when fetchJobUrl is true. Fetched server-side through an SSRF-hardened HTTPS-only fetcher (blocks localhost/private/link-local IPs, pins the resolved IP for the whole request, caps redirects to 3, response size to 2MB, and timeout to 8s).

        fetch_job_url : typing.Optional[bool]

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsAnalyzeResponse
            Analysis completed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ats.analyze_ats_resume(
            resume="Jane Doe\nSoftware Engineer\n...",
            job_description="We are looking for a Software Engineer with React experience...",
            fetch_job_url=False,
            request_id="ats-analyze-8f3ac1e2b9",
        )
        """
        _response = self._raw_client.analyze_ats_resume(
            resume=resume,
            request_id=request_id,
            job_description=job_description,
            job_url=job_url,
            fetch_job_url=fetch_job_url,
            layout=layout,
            request_options=request_options,
        )
        return _response.data

    def convert_ats_resume(
        self, *, resume: str, request_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsConvertResumeResponse:
        """
        Uses AI to convert raw resume text into structured JSON Resume-shaped fields. Requires an
        active AI Credits or Bundle entitlement, and spends credits independently of the shared ATS
        scan quota above. Requires the `ai:write` API key scope when called with an API key.

        Parameters
        ----------
        resume : str
            Raw resume text to convert into structured JSON Resume fields.

        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsConvertResumeResponse
            Resume converted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ats.convert_ats_resume(
            resume="Jane Doe\nSoftware Engineer\n...",
            request_id="ats-convert-8f3ac1e2b9",
        )
        """
        _response = self._raw_client.convert_ats_resume(
            resume=resume, request_id=request_id, request_options=request_options
        )
        return _response.data


class AsyncAtsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAtsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAtsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAtsClient
        """
        return self._raw_client

    async def get_ats_quota(self, *, request_options: typing.Optional[RequestOptions] = None) -> AtsQuotaResponse:
        """
        Returns the caller's current ATS scan quota status. This endpoint works for anonymous
        callers too (quota is keyed by a hashed IP when unauthenticated).

        There is a single shared scan-quota bucket for both the deterministic `/ats/check` scan and
        the AI-powered `/ats/analyze` deep analysis — they are **not** two separate quotas. Limits:

        - Anonymous: 1 scan / 48 hours
        - Free logged-in: 2 scans / 24 hours
        - Subscriber (active AI Credits or Bundle plan): 300 scans / billing period

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsQuotaResponse
            Quota fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ats.get_ats_quota()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ats_quota(request_options=request_options)
        return _response.data

    async def extract_ats_resume_text(
        self, *, resume: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsExtractResponse:
        """
        Extracts plain text from an uploaded resume file (PDF, DOCX, TXT, Markdown, or JSON, max 5MB)
        for use as the `resume` field on `/ats/check` or `/ats/analyze`. Does not consume ATS scan
        quota — only the check/analyze endpoints do.

        Parameters
        ----------
        resume : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsExtractResponse
            Text extracted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ats.extract_ats_resume_text()


        asyncio.run(main())
        """
        _response = await self._raw_client.extract_ats_resume_text(resume=resume, request_options=request_options)
        return _response.data

    async def check_ats_resume(
        self,
        *,
        resume: AtsCheckRequestResume,
        job_description: typing.Optional[str] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsCheckResponse:
        """
        Runs the free, rule-based ATS readiness scan — no AI call is made. Works for anonymous
        callers. Consumes one unit from the shared ATS scan quota (see `GET /ats/quota`).

        Parameters
        ----------
        resume : AtsCheckRequestResume
            Resume text, or a JSON Resume-shaped object. Either is accepted.

        job_description : typing.Optional[str]
            Optional plain-text job description to compute a jobMatchScore against.

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCheckResponse
            Scan completed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ats.check_ats_resume(
                resume="Jane Doe\nSoftware Engineer\n...",
                job_description="We are looking for a Software Engineer with React experience...",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_ats_resume(
            resume=resume, job_description=job_description, layout=layout, request_options=request_options
        )
        return _response.data

    async def analyze_ats_resume(
        self,
        *,
        resume: AtsAnalyzeRequestResume,
        request_id: str,
        job_description: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        fetch_job_url: typing.Optional[bool] = OMIT,
        layout: typing.Optional[AtsLayoutSignals] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsAnalyzeResponse:
        """
        Runs the deterministic scan plus an AI deep-analysis pass on top of it (explanation, missing
        evidence, keyword opportunities, prioritized fixes). Requires authentication. Consumes one
        unit from the same shared ATS scan quota as `/ats/check` — this is not a second, separate
        quota. Requires the `ai:write` API key scope when called with an API key.

        Optionally fetches a job description from a URL instead of requiring pasted text
        (`fetchJobUrl: true` + `jobUrl`). The fetch is SSRF-hardened: HTTPS-only on the standard port,
        rejects localhost/private/link-local addresses, resolves DNS once and pins that IP for the
        whole request (including redirects), and caps redirects to 3, response size to 2MB, and the
        request timeout to 8 seconds.

        Parameters
        ----------
        resume : AtsAnalyzeRequestResume

        request_id : str
            Client-generated idempotency key for the underlying AI credit reservation.

        job_description : typing.Optional[str]

        job_url : typing.Optional[str]
            Required when fetchJobUrl is true. Fetched server-side through an SSRF-hardened HTTPS-only fetcher (blocks localhost/private/link-local IPs, pins the resolved IP for the whole request, caps redirects to 3, response size to 2MB, and timeout to 8s).

        fetch_job_url : typing.Optional[bool]

        layout : typing.Optional[AtsLayoutSignals]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsAnalyzeResponse
            Analysis completed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ats.analyze_ats_resume(
                resume="Jane Doe\nSoftware Engineer\n...",
                job_description="We are looking for a Software Engineer with React experience...",
                fetch_job_url=False,
                request_id="ats-analyze-8f3ac1e2b9",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_ats_resume(
            resume=resume,
            request_id=request_id,
            job_description=job_description,
            job_url=job_url,
            fetch_job_url=fetch_job_url,
            layout=layout,
            request_options=request_options,
        )
        return _response.data

    async def convert_ats_resume(
        self, *, resume: str, request_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsConvertResumeResponse:
        """
        Uses AI to convert raw resume text into structured JSON Resume-shaped fields. Requires an
        active AI Credits or Bundle entitlement, and spends credits independently of the shared ATS
        scan quota above. Requires the `ai:write` API key scope when called with an API key.

        Parameters
        ----------
        resume : str
            Raw resume text to convert into structured JSON Resume fields.

        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsConvertResumeResponse
            Resume converted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ats.convert_ats_resume(
                resume="Jane Doe\nSoftware Engineer\n...",
                request_id="ats-convert-8f3ac1e2b9",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.convert_ats_resume(
            resume=resume, request_id=request_id, request_options=request_options
        )
        return _response.data
