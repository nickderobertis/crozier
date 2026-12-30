

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDocumentsClient, RawDocumentsClient


class DocumentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDocumentsClient
        """
        return self._raw_client

    def get_documents(
        self, *, language_code: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Gets an array of available documents. If language_code is given, only documents available in that language are returned.

        Parameters
        ----------
        language_code : typing.Optional[str]
            Two-letter (ISO 639-1) language code.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Array of document filenames

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.get_documents()
        """
        _response = self._raw_client.get_documents(language_code=language_code, request_options=request_options)
        return _response.data

    def get_documents_document(
        self,
        document: str,
        *,
        language_code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Gets a URL for the given document in language_code (if specified and available) or English.

        Parameters
        ----------
        document : str
            filename of the document

        language_code : typing.Optional[str]
            Two-letter (ISO 639-1) language code.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            URL for the document

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.get_documents_document(
            document="document",
        )
        """
        _response = self._raw_client.get_documents_document(
            document, language_code=language_code, request_options=request_options
        )
        return _response.data


class AsyncDocumentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDocumentsClient
        """
        return self._raw_client

    async def get_documents(
        self, *, language_code: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Gets an array of available documents. If language_code is given, only documents available in that language are returned.

        Parameters
        ----------
        language_code : typing.Optional[str]
            Two-letter (ISO 639-1) language code.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Array of document filenames

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.get_documents()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_documents(language_code=language_code, request_options=request_options)
        return _response.data

    async def get_documents_document(
        self,
        document: str,
        *,
        language_code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Gets a URL for the given document in language_code (if specified and available) or English.

        Parameters
        ----------
        document : str
            filename of the document

        language_code : typing.Optional[str]
            Two-letter (ISO 639-1) language code.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            URL for the document

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.get_documents_document(
                document="document",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_documents_document(
            document, language_code=language_code, request_options=request_options
        )
        return _response.data
