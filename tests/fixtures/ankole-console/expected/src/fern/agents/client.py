

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.agent_library_document_response import AgentLibraryDocumentResponse
from ..types.agent_library_documents_response import AgentLibraryDocumentsResponse
from ..types.agent_list_response import AgentListResponse
from ..types.agent_response import AgentResponse
from ..types.agent_skill_lessons_response import AgentSkillLessonsResponse
from ..types.model_profile_response import ModelProfileResponse
from ..types.model_profiles_response import ModelProfilesResponse
from ..types.provider_hosted_response import ProviderHostedResponse
from ..types.token_quota_response import TokenQuotaResponse
from .raw_client import AsyncRawAgentsClient, RawAgentsClient
from .types.agent_create_request_group_memory_disclosure_mode import AgentCreateRequestGroupMemoryDisclosureMode
from .types.agent_update_request_group_memory_disclosure_mode import AgentUpdateRequestGroupMemoryDisclosureMode
from .types.ankole_web_agent_library_controller_update_request_document_kind import (
    AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind,
)


OMIT = typing.cast(typing.Any, ...)


class AgentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAgentsClient
        """
        return self._raw_client

    def ankole_web_agent_controller_reset_token_quota(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_reset_token_quota(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_reset_token_quota(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_controller_put_model_profile(
        self,
        agent_uid: str,
        profile: str,
        *,
        context_length: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        provider_id: typing.Optional[str] = OMIT,
        provider_options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelProfileResponse:
        """
        Parameters
        ----------
        agent_uid : str


        profile : str


        context_length : typing.Optional[int]

        description : typing.Optional[str]

        model : typing.Optional[str]

        provider_id : typing.Optional[str]

        provider_options : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProfileResponse
            Model profile

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_put_model_profile(
            agent_uid="agent_uid",
            profile="profile",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_put_model_profile(
            agent_uid,
            profile,
            context_length=context_length,
            description=description,
            model=model,
            provider_id=provider_id,
            provider_options=provider_options,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_agent_controller_delete_model_profile(
        self, agent_uid: str, profile: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelProfileResponse:
        """
        Parameters
        ----------
        agent_uid : str


        profile : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProfileResponse
            Model profile

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_delete_model_profile(
            agent_uid="agent_uid",
            profile="profile",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_delete_model_profile(
            agent_uid, profile, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_controller_show(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_show(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_show(agent_uid, request_options=request_options)
        return _response.data

    def ankole_web_agent_controller_delete(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_delete(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_delete(agent_uid, request_options=request_options)
        return _response.data

    def ankole_web_agent_controller_update(
        self,
        agent_uid: str,
        *,
        avatar_url: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        group_memory_disclosure_mode: typing.Optional[AgentUpdateRequestGroupMemoryDisclosureMode] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        owner_principal_uid: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        avatar_url : typing.Optional[str]

        display_name : typing.Optional[str]

        group_memory_disclosure_mode : typing.Optional[AgentUpdateRequestGroupMemoryDisclosureMode]

        options : typing.Optional[typing.Dict[str, typing.Any]]

        owner_principal_uid : typing.Optional[str]

        role : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_update(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_update(
            agent_uid,
            avatar_url=avatar_url,
            display_name=display_name,
            group_memory_disclosure_mode=group_memory_disclosure_mode,
            options=options,
            owner_principal_uid=owner_principal_uid,
            role=role,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_agent_skill_lesson_controller_retire(
        self, agent_uid: str, lesson_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSkillLessonsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        lesson_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSkillLessonsResponse
            Agent skill lessons

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_skill_lesson_controller_retire(
            agent_uid="agent_uid",
            lesson_id="lesson_id",
        )
        """
        _response = self._raw_client.ankole_web_agent_skill_lesson_controller_retire(
            agent_uid, lesson_id, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentListResponse
            Agents

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_index()
        """
        _response = self._raw_client.ankole_web_agent_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_agent_controller_create(
        self,
        *,
        display_name: str,
        owner_principal_uid: str,
        role: str,
        uid: str,
        avatar_url: typing.Optional[str] = OMIT,
        group_memory_disclosure_mode: typing.Optional[AgentCreateRequestGroupMemoryDisclosureMode] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentResponse:
        """
        Parameters
        ----------
        display_name : str

        owner_principal_uid : str

        role : str

        uid : str

        avatar_url : typing.Optional[str]

        group_memory_disclosure_mode : typing.Optional[AgentCreateRequestGroupMemoryDisclosureMode]

        options : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_create(
            display_name="display_name",
            owner_principal_uid="owner_principal_uid",
            role="role",
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_create(
            display_name=display_name,
            owner_principal_uid=owner_principal_uid,
            role=role,
            uid=uid,
            avatar_url=avatar_url,
            group_memory_disclosure_mode=group_memory_disclosure_mode,
            options=options,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_agent_controller_index_model_profiles(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelProfilesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProfilesResponse
            Model profiles

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_index_model_profiles(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_index_model_profiles(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_skill_lesson_controller_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSkillLessonsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSkillLessonsResponse
            Agent skill lessons

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_skill_lesson_controller_index(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_skill_lesson_controller_index(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_skill_lesson_controller_create(
        self, agent_uid: str, *, content: str, skill_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSkillLessonsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        content : str

        skill_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSkillLessonsResponse
            Agent skill lessons

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_skill_lesson_controller_create(
            agent_uid="agent_uid",
            content="content",
            skill_name="skill_name",
        )
        """
        _response = self._raw_client.ankole_web_agent_skill_lesson_controller_create(
            agent_uid, content=content, skill_name=skill_name, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_controller_show_token_quota(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_show_token_quota(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_show_token_quota(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_controller_put_token_quota(
        self,
        agent_uid: str,
        *,
        limit_tokens: int,
        period_days: int,
        period_start_at: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        limit_tokens : int

        period_days : int

        period_start_at : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_put_token_quota(
            agent_uid="agent_uid",
            limit_tokens=1,
            period_days=1,
            period_start_at="period_start_at",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_put_token_quota(
            agent_uid,
            limit_tokens=limit_tokens,
            period_days=period_days,
            period_start_at=period_start_at,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_agent_controller_delete_token_quota(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_delete_token_quota(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_delete_token_quota(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_controller_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryDocumentsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryDocumentsResponse
            Agent library documents

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_library_controller_index(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_library_controller_index(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_controller_update(
        self,
        agent_uid: str,
        document_kind: AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind,
        *,
        content: str,
        expected_content_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentLibraryDocumentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        document_kind : AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind


        content : str

        expected_content_hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryDocumentResponse
            Agent library document

        Examples
        --------
        from fern.agents import AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_library_controller_update(
            agent_uid="agent_uid",
            document_kind=AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind.MISSION,
            content="content",
            expected_content_hash="expected_content_hash",
        )
        """
        _response = self._raw_client.ankole_web_agent_library_controller_update(
            agent_uid,
            document_kind,
            content=content,
            expected_content_hash=expected_content_hash,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_agent_controller_put_provider_hosted(
        self,
        agent_uid: str,
        *,
        image_generate: typing.Optional[bool] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderHostedResponse:
        """
        Parameters
        ----------
        agent_uid : str


        image_generate : typing.Optional[bool]

        web_search : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderHostedResponse
            Provider hosted capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_put_provider_hosted(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_put_provider_hosted(
            agent_uid, image_generate=image_generate, web_search=web_search, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_controller_enable(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agents.ankole_web_agent_controller_enable(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_controller_enable(agent_uid, request_options=request_options)
        return _response.data


class AsyncAgentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAgentsClient
        """
        return self._raw_client

    async def ankole_web_agent_controller_reset_token_quota(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_reset_token_quota(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_reset_token_quota(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_put_model_profile(
        self,
        agent_uid: str,
        profile: str,
        *,
        context_length: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        provider_id: typing.Optional[str] = OMIT,
        provider_options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelProfileResponse:
        """
        Parameters
        ----------
        agent_uid : str


        profile : str


        context_length : typing.Optional[int]

        description : typing.Optional[str]

        model : typing.Optional[str]

        provider_id : typing.Optional[str]

        provider_options : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProfileResponse
            Model profile

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_put_model_profile(
                agent_uid="agent_uid",
                profile="profile",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_put_model_profile(
            agent_uid,
            profile,
            context_length=context_length,
            description=description,
            model=model,
            provider_id=provider_id,
            provider_options=provider_options,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_agent_controller_delete_model_profile(
        self, agent_uid: str, profile: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelProfileResponse:
        """
        Parameters
        ----------
        agent_uid : str


        profile : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProfileResponse
            Model profile

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_delete_model_profile(
                agent_uid="agent_uid",
                profile="profile",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_delete_model_profile(
            agent_uid, profile, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_show(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_show(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_show(agent_uid, request_options=request_options)
        return _response.data

    async def ankole_web_agent_controller_delete(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_delete(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_delete(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_update(
        self,
        agent_uid: str,
        *,
        avatar_url: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        group_memory_disclosure_mode: typing.Optional[AgentUpdateRequestGroupMemoryDisclosureMode] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        owner_principal_uid: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        avatar_url : typing.Optional[str]

        display_name : typing.Optional[str]

        group_memory_disclosure_mode : typing.Optional[AgentUpdateRequestGroupMemoryDisclosureMode]

        options : typing.Optional[typing.Dict[str, typing.Any]]

        owner_principal_uid : typing.Optional[str]

        role : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_update(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_update(
            agent_uid,
            avatar_url=avatar_url,
            display_name=display_name,
            group_memory_disclosure_mode=group_memory_disclosure_mode,
            options=options,
            owner_principal_uid=owner_principal_uid,
            role=role,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_agent_skill_lesson_controller_retire(
        self, agent_uid: str, lesson_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSkillLessonsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        lesson_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSkillLessonsResponse
            Agent skill lessons

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_skill_lesson_controller_retire(
                agent_uid="agent_uid",
                lesson_id="lesson_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_skill_lesson_controller_retire(
            agent_uid, lesson_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentListResponse
            Agents

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_index(request_options=request_options)
        return _response.data

    async def ankole_web_agent_controller_create(
        self,
        *,
        display_name: str,
        owner_principal_uid: str,
        role: str,
        uid: str,
        avatar_url: typing.Optional[str] = OMIT,
        group_memory_disclosure_mode: typing.Optional[AgentCreateRequestGroupMemoryDisclosureMode] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentResponse:
        """
        Parameters
        ----------
        display_name : str

        owner_principal_uid : str

        role : str

        uid : str

        avatar_url : typing.Optional[str]

        group_memory_disclosure_mode : typing.Optional[AgentCreateRequestGroupMemoryDisclosureMode]

        options : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_create(
                display_name="display_name",
                owner_principal_uid="owner_principal_uid",
                role="role",
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_create(
            display_name=display_name,
            owner_principal_uid=owner_principal_uid,
            role=role,
            uid=uid,
            avatar_url=avatar_url,
            group_memory_disclosure_mode=group_memory_disclosure_mode,
            options=options,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_agent_controller_index_model_profiles(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelProfilesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProfilesResponse
            Model profiles

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_index_model_profiles(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_index_model_profiles(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_skill_lesson_controller_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSkillLessonsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSkillLessonsResponse
            Agent skill lessons

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_skill_lesson_controller_index(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_skill_lesson_controller_index(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_skill_lesson_controller_create(
        self, agent_uid: str, *, content: str, skill_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSkillLessonsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        content : str

        skill_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSkillLessonsResponse
            Agent skill lessons

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_skill_lesson_controller_create(
                agent_uid="agent_uid",
                content="content",
                skill_name="skill_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_skill_lesson_controller_create(
            agent_uid, content=content, skill_name=skill_name, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_show_token_quota(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_show_token_quota(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_show_token_quota(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_put_token_quota(
        self,
        agent_uid: str,
        *,
        limit_tokens: int,
        period_days: int,
        period_start_at: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        limit_tokens : int

        period_days : int

        period_start_at : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_put_token_quota(
                agent_uid="agent_uid",
                limit_tokens=1,
                period_days=1,
                period_start_at="period_start_at",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_put_token_quota(
            agent_uid,
            limit_tokens=limit_tokens,
            period_days=period_days,
            period_start_at=period_start_at,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_agent_controller_delete_token_quota(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenQuotaResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenQuotaResponse
            Token quota

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_delete_token_quota(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_delete_token_quota(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_controller_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryDocumentsResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryDocumentsResponse
            Agent library documents

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_library_controller_index(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_controller_index(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_controller_update(
        self,
        agent_uid: str,
        document_kind: AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind,
        *,
        content: str,
        expected_content_hash: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentLibraryDocumentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        document_kind : AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind


        content : str

        expected_content_hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryDocumentResponse
            Agent library document

        Examples
        --------
        import asyncio

        from fern.agents import AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_library_controller_update(
                agent_uid="agent_uid",
                document_kind=AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind.MISSION,
                content="content",
                expected_content_hash="expected_content_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_controller_update(
            agent_uid,
            document_kind,
            content=content,
            expected_content_hash=expected_content_hash,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_agent_controller_put_provider_hosted(
        self,
        agent_uid: str,
        *,
        image_generate: typing.Optional[bool] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderHostedResponse:
        """
        Parameters
        ----------
        agent_uid : str


        image_generate : typing.Optional[bool]

        web_search : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderHostedResponse
            Provider hosted capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_put_provider_hosted(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_put_provider_hosted(
            agent_uid, image_generate=image_generate, web_search=web_search, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_controller_enable(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentResponse
            Agent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agents.ankole_web_agent_controller_enable(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_controller_enable(
            agent_uid, request_options=request_options
        )
        return _response.data
