

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.input_message import InputMessage
from ..types.response_object import ResponseObject
from ..types.text_param import TextParam
from .raw_client import AsyncRawResponsesClient, RawResponsesClient
from .types.create_response_request_model import CreateResponseRequestModel


OMIT = typing.cast(typing.Any, ...)


class ResponsesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResponsesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResponsesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResponsesClient
        """
        return self._raw_client

    def create_response(
        self,
        *,
        background: bool,
        input: typing.Sequence[InputMessage],
        model: CreateResponseRequestModel,
        temperature: float,
        metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        text: typing.Optional[TextParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseObject:
        """
        Creates a model response (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Added in *version 0.16.2*: `stream` field: when true, relays the answer as server-sent events instead of a background job

        Parameters
        ----------
        background : bool

        input : typing.Sequence[InputMessage]

        model : CreateResponseRequestModel

        temperature : float

        metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        stream : typing.Optional[bool]

        text : typing.Optional[TextParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseObject
            Successful Response

        Examples
        --------
        from fern.responses import CreateResponseRequestModel

        from fern import FernApi, InputMessage, InputMessageRole

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.responses.create_response(
            background=True,
            input=[
                InputMessage(
                    role=InputMessageRole.USER,
                    content="content",
                )
            ],
            model=CreateResponseRequestModel.GPT35TURBO,
            temperature=1.1,
        )
        """
        _response = self._raw_client.create_response(
            background=background,
            input=input,
            model=model,
            temperature=temperature,
            metadata=metadata,
            stream=stream,
            text=text,
            request_options=request_options,
        )
        return _response.data

    def get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseObject:
        """
        Retrieves a model response by ID. Use to poll status of background responses (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseObject
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.responses.get_response(
            response_id="response_id",
        )
        """
        _response = self._raw_client.get_response(response_id, request_options=request_options)
        return _response.data


class AsyncResponsesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResponsesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResponsesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResponsesClient
        """
        return self._raw_client

    async def create_response(
        self,
        *,
        background: bool,
        input: typing.Sequence[InputMessage],
        model: CreateResponseRequestModel,
        temperature: float,
        metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        text: typing.Optional[TextParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseObject:
        """
        Creates a model response (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Added in *version 0.16.2*: `stream` field: when true, relays the answer as server-sent events instead of a background job

        Parameters
        ----------
        background : bool

        input : typing.Sequence[InputMessage]

        model : CreateResponseRequestModel

        temperature : float

        metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        stream : typing.Optional[bool]

        text : typing.Optional[TextParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseObject
            Successful Response

        Examples
        --------
        import asyncio

        from fern.responses import CreateResponseRequestModel

        from fern import AsyncFernApi, InputMessage, InputMessageRole

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.responses.create_response(
                background=True,
                input=[
                    InputMessage(
                        role=InputMessageRole.USER,
                        content="content",
                    )
                ],
                model=CreateResponseRequestModel.GPT35TURBO,
                temperature=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_response(
            background=background,
            input=input,
            model=model,
            temperature=temperature,
            metadata=metadata,
            stream=stream,
            text=text,
            request_options=request_options,
        )
        return _response.data

    async def get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseObject:
        """
        Retrieves a model response by ID. Use to poll status of background responses (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseObject
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.responses.get_response(
                response_id="response_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_response(response_id, request_options=request_options)
        return _response.data
