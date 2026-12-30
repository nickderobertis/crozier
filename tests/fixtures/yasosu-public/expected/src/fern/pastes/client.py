

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_paste_response import CreatePasteResponse
from ..types.get_paste_model import GetPasteModel
from .raw_client import AsyncRawPastesClient, RawPastesClient


OMIT = typing.cast(typing.Any, ...)


class PastesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPastesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPastesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPastesClient
        """
        return self._raw_client

    def create_paste(
        self,
        *,
        content: str,
        url: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[int] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePasteResponse:
        """
        Creates a new paste for the current user
        ### URL Shortening
        Provide a valid URL in the `content` field to create a shortened URL paste:
        - It will redirect the user to the target URL when accessed from the browser
        - The `contentType` will be set to `url`
        > [!note]
        A valid URL is defined by the [WHATWG URL Specification](https://url.spec.whatwg.org/)<br />
        Only **HTTP** and **HTTPS** protocols are allowed

        Parameters
        ----------
        content : str
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            When providing a URL, it will be automatically detected and treated as a shortened URL paste.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it.
            Will be generated if not specified. Must not be used by existing paste

        expiration_time : typing.Optional[int]
            Expiration time in seconds. If not specified, paste will not expire

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePasteResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pastes.create_paste(
            content="content",
        )
        """
        _response = self._raw_client.create_paste(
            content=content,
            url=url,
            expiration_time=expiration_time,
            code_language=code_language,
            request_options=request_options,
        )
        return _response.data

    def get_paste(self, url: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetPasteModel:
        """
        Returns a paste with the specified URL

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPasteModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pastes.get_paste(
            url="url",
        )
        """
        _response = self._raw_client.get_paste(url, request_options=request_options)
        return _response.data

    def delete_paste(self, url: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a paste that belongs to the current user

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pastes.delete_paste(
            url="url",
        )
        """
        _response = self._raw_client.delete_paste(url, request_options=request_options)
        return _response.data

    def update_paste(
        self,
        url_path_param: str,
        *,
        url: typing.Optional[str] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePasteResponse:
        """
        Updates a paste that belongs to the current user. Only pastes with `contentType=text` can be updated.
        At least one field must be not null for a successful response

        Parameters
        ----------
        url_path_param : str

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        content : typing.Optional[str]
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePasteResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pastes.update_paste(
            url_path_param="url",
        )
        """
        _response = self._raw_client.update_paste(
            url_path_param, url=url, code_language=code_language, content=content, request_options=request_options
        )
        return _response.data


class AsyncPastesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPastesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPastesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPastesClient
        """
        return self._raw_client

    async def create_paste(
        self,
        *,
        content: str,
        url: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[int] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePasteResponse:
        """
        Creates a new paste for the current user
        ### URL Shortening
        Provide a valid URL in the `content` field to create a shortened URL paste:
        - It will redirect the user to the target URL when accessed from the browser
        - The `contentType` will be set to `url`
        > [!note]
        A valid URL is defined by the [WHATWG URL Specification](https://url.spec.whatwg.org/)<br />
        Only **HTTP** and **HTTPS** protocols are allowed

        Parameters
        ----------
        content : str
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            When providing a URL, it will be automatically detected and treated as a shortened URL paste.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it.
            Will be generated if not specified. Must not be used by existing paste

        expiration_time : typing.Optional[int]
            Expiration time in seconds. If not specified, paste will not expire

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePasteResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pastes.create_paste(
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_paste(
            content=content,
            url=url,
            expiration_time=expiration_time,
            code_language=code_language,
            request_options=request_options,
        )
        return _response.data

    async def get_paste(self, url: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetPasteModel:
        """
        Returns a paste with the specified URL

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPasteModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pastes.get_paste(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_paste(url, request_options=request_options)
        return _response.data

    async def delete_paste(self, url: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a paste that belongs to the current user

        Parameters
        ----------
        url : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pastes.delete_paste(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_paste(url, request_options=request_options)
        return _response.data

    async def update_paste(
        self,
        url_path_param: str,
        *,
        url: typing.Optional[str] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePasteResponse:
        """
        Updates a paste that belongs to the current user. Only pastes with `contentType=text` can be updated.
        At least one field must be not null for a successful response

        Parameters
        ----------
        url_path_param : str

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        content : typing.Optional[str]
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePasteResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pastes.update_paste(
                url_path_param="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_paste(
            url_path_param, url=url, code_language=code_language, content=content, request_options=request_options
        )
        return _response.data
