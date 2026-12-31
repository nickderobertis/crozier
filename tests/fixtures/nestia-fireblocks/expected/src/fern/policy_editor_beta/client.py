

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.draft_review_and_validation_response import DraftReviewAndValidationResponse
from ..types.policy_and_validation_response import PolicyAndValidationResponse
from ..types.policy_rule import PolicyRule
from ..types.publish_result import PublishResult
from .raw_client import AsyncRawPolicyEditorBetaClient, RawPolicyEditorBetaClient


OMIT = typing.cast(typing.Any, ...)


class PolicyEditorBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPolicyEditorBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPolicyEditorBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPolicyEditorBetaClient
        """
        return self._raw_client

    def get_the_active_policy_and_its_validation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PolicyAndValidationResponse:
        """
        Returns the active policy and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PolicyAndValidationResponse
            A policy object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.policy_editor_beta.get_the_active_policy_and_its_validation()
        """
        _response = self._raw_client.get_the_active_policy_and_its_validation(request_options=request_options)
        return _response.data

    def get_the_active_draft(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DraftReviewAndValidationResponse:
        """
        Returns the active draft and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DraftReviewAndValidationResponse
            A draft validation response object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.policy_editor_beta.get_the_active_draft()
        """
        _response = self._raw_client.get_the_active_draft(request_options=request_options)
        return _response.data

    def send_publish_request_for_a_certain_draft_id(
        self, *, draft_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PublishResult:
        """
        Send publish request of certain draft id and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        draft_id : typing.Optional[str]
            draft unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishResult
            A policy publish result object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.policy_editor_beta.send_publish_request_for_a_certain_draft_id()
        """
        _response = self._raw_client.send_publish_request_for_a_certain_draft_id(
            draft_id=draft_id, request_options=request_options
        )
        return _response.data

    def update_the_draft_with_a_new_set_of_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DraftReviewAndValidationResponse:
        """
        Update the draft and return its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            rules to update the draft with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DraftReviewAndValidationResponse
            A draft validation response object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.policy_editor_beta.update_the_draft_with_a_new_set_of_rules()
        """
        _response = self._raw_client.update_the_draft_with_a_new_set_of_rules(
            rules=rules, request_options=request_options
        )
        return _response.data

    def send_publish_request_for_a_set_of_policy_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishResult:
        """
        Send publish request of set of policy rules and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            Policy rules to publish

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishResult
            A policy publish result object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.policy_editor_beta.send_publish_request_for_a_set_of_policy_rules()
        """
        _response = self._raw_client.send_publish_request_for_a_set_of_policy_rules(
            rules=rules, request_options=request_options
        )
        return _response.data


class AsyncPolicyEditorBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPolicyEditorBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPolicyEditorBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPolicyEditorBetaClient
        """
        return self._raw_client

    async def get_the_active_policy_and_its_validation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PolicyAndValidationResponse:
        """
        Returns the active policy and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PolicyAndValidationResponse
            A policy object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_editor_beta.get_the_active_policy_and_its_validation()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_active_policy_and_its_validation(request_options=request_options)
        return _response.data

    async def get_the_active_draft(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DraftReviewAndValidationResponse:
        """
        Returns the active draft and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DraftReviewAndValidationResponse
            A draft validation response object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_editor_beta.get_the_active_draft()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_active_draft(request_options=request_options)
        return _response.data

    async def send_publish_request_for_a_certain_draft_id(
        self, *, draft_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PublishResult:
        """
        Send publish request of certain draft id and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        draft_id : typing.Optional[str]
            draft unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishResult
            A policy publish result object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_editor_beta.send_publish_request_for_a_certain_draft_id()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_publish_request_for_a_certain_draft_id(
            draft_id=draft_id, request_options=request_options
        )
        return _response.data

    async def update_the_draft_with_a_new_set_of_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DraftReviewAndValidationResponse:
        """
        Update the draft and return its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            rules to update the draft with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DraftReviewAndValidationResponse
            A draft validation response object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_editor_beta.update_the_draft_with_a_new_set_of_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_the_draft_with_a_new_set_of_rules(
            rules=rules, request_options=request_options
        )
        return _response.data

    async def send_publish_request_for_a_set_of_policy_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishResult:
        """
        Send publish request of set of policy rules and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            Policy rules to publish

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishResult
            A policy publish result object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_editor_beta.send_publish_request_for_a_set_of_policy_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_publish_request_for_a_set_of_policy_rules(
            rules=rules, request_options=request_options
        )
        return _response.data
