

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.rules_v1create_question_response import RulesV1CreateQuestionResponse
from ..types.rules_v1delete_question_response import RulesV1DeleteQuestionResponse
from ..types.rules_v1get_random_questions_response import RulesV1GetRandomQuestionsResponse
from ..types.rules_v1list_questions_response import RulesV1ListQuestionsResponse
from .raw_client import AsyncRawRuleserviceClient, RawRuleserviceClient


OMIT = typing.cast(typing.Any, ...)


class RuleserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRuleserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRuleserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRuleserviceClient
        """
        return self._raw_client

    def createquestion(
        self, *, question: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1CreateQuestionResponse:
        """
        Creates a new rule question. Requires admin privileges.

         Errors:
           - INVALID_ARGUMENT (400): question is empty
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        question : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1CreateQuestionResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ruleservice.createquestion()
        """
        _response = self._raw_client.createquestion(question=question, request_options=request_options)
        return _response.data

    def deletequestion(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1DeleteQuestionResponse:
        """
        Deletes a rule question by ID. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - NOT_FOUND (404): question not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1DeleteQuestionResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ruleservice.deletequestion(
            id="id",
        )
        """
        _response = self._raw_client.deletequestion(id, request_options=request_options)
        return _response.data

    def getrandomquestions(
        self, *, count: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1GetRandomQuestionsResponse:
        """
        Returns random questions about server rules.

         Defaults to 5 questions if count is not specified.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        count : typing.Optional[int]
            Count of questions to return, if not specified, returns 5 questions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1GetRandomQuestionsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ruleservice.getrandomquestions()
        """
        _response = self._raw_client.getrandomquestions(count=count, request_options=request_options)
        return _response.data

    def listquestions(self, *, request_options: typing.Optional[RequestOptions] = None) -> RulesV1ListQuestionsResponse:
        """
        Returns all rule questions. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1ListQuestionsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ruleservice.listquestions()
        """
        _response = self._raw_client.listquestions(request_options=request_options)
        return _response.data


class AsyncRuleserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRuleserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRuleserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRuleserviceClient
        """
        return self._raw_client

    async def createquestion(
        self, *, question: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1CreateQuestionResponse:
        """
        Creates a new rule question. Requires admin privileges.

         Errors:
           - INVALID_ARGUMENT (400): question is empty
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        question : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1CreateQuestionResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ruleservice.createquestion()


        asyncio.run(main())
        """
        _response = await self._raw_client.createquestion(question=question, request_options=request_options)
        return _response.data

    async def deletequestion(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1DeleteQuestionResponse:
        """
        Deletes a rule question by ID. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - NOT_FOUND (404): question not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1DeleteQuestionResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ruleservice.deletequestion(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletequestion(id, request_options=request_options)
        return _response.data

    async def getrandomquestions(
        self, *, count: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1GetRandomQuestionsResponse:
        """
        Returns random questions about server rules.

         Defaults to 5 questions if count is not specified.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        count : typing.Optional[int]
            Count of questions to return, if not specified, returns 5 questions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1GetRandomQuestionsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ruleservice.getrandomquestions()


        asyncio.run(main())
        """
        _response = await self._raw_client.getrandomquestions(count=count, request_options=request_options)
        return _response.data

    async def listquestions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RulesV1ListQuestionsResponse:
        """
        Returns all rule questions. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesV1ListQuestionsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ruleservice.listquestions()


        asyncio.run(main())
        """
        _response = await self._raw_client.listquestions(request_options=request_options)
        return _response.data
