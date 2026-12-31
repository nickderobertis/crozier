

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ai_action_key import AiActionKey
from ..types.ai_actions_response import AiActionsResponse
from ..types.ai_generate_response import AiGenerateResponse
from .raw_client import AsyncRawAiClient, RawAiClient
from .types.ai_generate_request_input import AiGenerateRequestInput
from .types.ai_generate_request_mode import AiGenerateRequestMode


OMIT = typing.cast(typing.Any, ...)


class AiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAiClient
        """
        return self._raw_client

    def get_ai_actions(self, *, request_options: typing.Optional[RequestOptions] = None) -> AiActionsResponse:
        """
        Lists every available AI generation action along with its Standard and Expert mode credit
        costs. Use this to build pricing UI before calling `/ai/generate`.

        Costs only — no user data is returned, and no credits are spent. This endpoint carries no
        scope requirement, but it is not open to the public: the request must carry an API key or
        originate from a whitelisted first-party origin, or it is rejected with `401`.

        The response always contains an entry for all seven action keys. **Treat this endpoint as the
        only source of truth for pricing** — the actual credit values come from server-side
        configuration and can change without a documentation update, so read them at runtime rather
        than hardcoding the illustrative numbers shown here.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiActionsResponse
            Actions fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ai.get_ai_actions()
        """
        _response = self._raw_client.get_ai_actions(request_options=request_options)
        return _response.data

    def generate_ai_content(
        self,
        *,
        action: AiActionKey,
        input: AiGenerateRequestInput,
        request_id: str,
        mode: typing.Optional[AiGenerateRequestMode] = OMIT,
        document_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGenerateResponse:
        """
        Runs an AI generation action (rewriting a section, generating a cover letter, tailoring a
        resume to a job description, etc). Requires the `ai:write` scope when called with an API key.

        Credits are handled with a two-phase reserve → commit/release flow: the cost for the chosen
        action + mode is reserved from the caller's AI credit wallet before the AI provider is called,
        then committed only after a successful response. If the AI call fails or errors out, the
        reservation is released instead of committed — a failed generation never burns credits.

        Expert mode uses a stronger, more expensive model than Standard mode for the same action.

        Parameters
        ----------
        action : AiActionKey

        input : AiGenerateRequestInput
            Required, though every field inside it is optional and defaults to an empty string. At
            least one of `text`, `context`, or `jobDescription` must be non-empty or the request fails
            with `400`. Per-action character limits apply — see `GET /ai/actions`.

        request_id : str
            Client-generated idempotency key. Credits are reserved against this id before generation and only committed on success — a failed or errored generation releases the reservation instead of spending credits.

        mode : typing.Optional[AiGenerateRequestMode]
            Expert mode uses a stronger model at a higher credit cost.

        document_id : typing.Optional[str]
            Optional document to associate the credit transaction with.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGenerateResponse
            Content generated successfully

        Examples
        --------
        from fern.ai import AiGenerateRequestInput, AiGenerateRequestMode

        from fern import AiActionKey, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ai.generate_ai_content(
            action=AiActionKey.GENERATE_COVER_LETTER,
            mode=AiGenerateRequestMode.STANDARD,
            input=AiGenerateRequestInput(
                text="",
                context="5 years of experience building React applications.",
                job_description="We are looking for a Senior Frontend Engineer...",
                instructions="Keep it under 300 words.",
            ),
            request_id="ai-gen-8f3ac1e2b9",
        )
        """
        _response = self._raw_client.generate_ai_content(
            action=action,
            input=input,
            request_id=request_id,
            mode=mode,
            document_id=document_id,
            request_options=request_options,
        )
        return _response.data


class AsyncAiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAiClient
        """
        return self._raw_client

    async def get_ai_actions(self, *, request_options: typing.Optional[RequestOptions] = None) -> AiActionsResponse:
        """
        Lists every available AI generation action along with its Standard and Expert mode credit
        costs. Use this to build pricing UI before calling `/ai/generate`.

        Costs only — no user data is returned, and no credits are spent. This endpoint carries no
        scope requirement, but it is not open to the public: the request must carry an API key or
        originate from a whitelisted first-party origin, or it is rejected with `401`.

        The response always contains an entry for all seven action keys. **Treat this endpoint as the
        only source of truth for pricing** — the actual credit values come from server-side
        configuration and can change without a documentation update, so read them at runtime rather
        than hardcoding the illustrative numbers shown here.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiActionsResponse
            Actions fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ai.get_ai_actions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ai_actions(request_options=request_options)
        return _response.data

    async def generate_ai_content(
        self,
        *,
        action: AiActionKey,
        input: AiGenerateRequestInput,
        request_id: str,
        mode: typing.Optional[AiGenerateRequestMode] = OMIT,
        document_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGenerateResponse:
        """
        Runs an AI generation action (rewriting a section, generating a cover letter, tailoring a
        resume to a job description, etc). Requires the `ai:write` scope when called with an API key.

        Credits are handled with a two-phase reserve → commit/release flow: the cost for the chosen
        action + mode is reserved from the caller's AI credit wallet before the AI provider is called,
        then committed only after a successful response. If the AI call fails or errors out, the
        reservation is released instead of committed — a failed generation never burns credits.

        Expert mode uses a stronger, more expensive model than Standard mode for the same action.

        Parameters
        ----------
        action : AiActionKey

        input : AiGenerateRequestInput
            Required, though every field inside it is optional and defaults to an empty string. At
            least one of `text`, `context`, or `jobDescription` must be non-empty or the request fails
            with `400`. Per-action character limits apply — see `GET /ai/actions`.

        request_id : str
            Client-generated idempotency key. Credits are reserved against this id before generation and only committed on success — a failed or errored generation releases the reservation instead of spending credits.

        mode : typing.Optional[AiGenerateRequestMode]
            Expert mode uses a stronger model at a higher credit cost.

        document_id : typing.Optional[str]
            Optional document to associate the credit transaction with.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGenerateResponse
            Content generated successfully

        Examples
        --------
        import asyncio

        from fern.ai import AiGenerateRequestInput, AiGenerateRequestMode

        from fern import AiActionKey, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ai.generate_ai_content(
                action=AiActionKey.GENERATE_COVER_LETTER,
                mode=AiGenerateRequestMode.STANDARD,
                input=AiGenerateRequestInput(
                    text="",
                    context="5 years of experience building React applications.",
                    job_description="We are looking for a Senior Frontend Engineer...",
                    instructions="Keep it under 300 words.",
                ),
                request_id="ai-gen-8f3ac1e2b9",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_ai_content(
            action=action,
            input=input,
            request_id=request_id,
            mode=mode,
            document_id=document_id,
            request_options=request_options,
        )
        return _response.data
