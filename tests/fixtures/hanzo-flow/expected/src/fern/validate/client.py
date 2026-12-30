

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.code_validation_response import CodeValidationResponse
from ..types.frontend_node_request_input import FrontendNodeRequestInput
from ..types.prompt_validation_response import PromptValidationResponse
from .raw_client import AsyncRawValidateClient, RawValidateClient


OMIT = typing.cast(typing.Any, ...)


class ValidateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawValidateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawValidateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawValidateClient
        """
        return self._raw_client

    def post_validate_code(
        self, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CodeValidationResponse:
        """
        Parameters
        ----------
        code : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CodeValidationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validate.post_validate_code(
            code="code",
        )
        """
        _response = self._raw_client.post_validate_code(code=code, request_options=request_options)
        return _response.data

    def post_validate_prompt(
        self,
        *,
        name: str,
        template: str,
        custom_fields: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        frontend_node: typing.Optional[FrontendNodeRequestInput] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PromptValidationResponse:
        """
        Parameters
        ----------
        name : str

        template : str

        custom_fields : typing.Optional[typing.Dict[str, typing.Any]]

        frontend_node : typing.Optional[FrontendNodeRequestInput]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PromptValidationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validate.post_validate_prompt(
            name="name",
            template="template",
        )
        """
        _response = self._raw_client.post_validate_prompt(
            name=name,
            template=template,
            custom_fields=custom_fields,
            frontend_node=frontend_node,
            request_options=request_options,
        )
        return _response.data


class AsyncValidateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawValidateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawValidateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawValidateClient
        """
        return self._raw_client

    async def post_validate_code(
        self, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CodeValidationResponse:
        """
        Parameters
        ----------
        code : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CodeValidationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validate.post_validate_code(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_validate_code(code=code, request_options=request_options)
        return _response.data

    async def post_validate_prompt(
        self,
        *,
        name: str,
        template: str,
        custom_fields: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        frontend_node: typing.Optional[FrontendNodeRequestInput] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PromptValidationResponse:
        """
        Parameters
        ----------
        name : str

        template : str

        custom_fields : typing.Optional[typing.Dict[str, typing.Any]]

        frontend_node : typing.Optional[FrontendNodeRequestInput]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PromptValidationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validate.post_validate_prompt(
                name="name",
                template="template",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_validate_prompt(
            name=name,
            template=template,
            custom_fields=custom_fields,
            frontend_node=frontend_node,
            request_options=request_options,
        )
        return _response.data
