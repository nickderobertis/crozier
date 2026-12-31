

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.document import Document
from ..types.document_list import DocumentList
from .raw_client import AsyncRawApiDocumentsClient, RawApiDocumentsClient


class ApiDocumentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiDocumentsClient
        """
        return self._raw_client

    def get_a_list_of_documents_of_an_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentList:
        """
        This operation can be used to retrive a list of documents belonging to an API by providing the id of the API.

        `X-WSO2-Tenant` header can be used to retrive documents of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's documents, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentList
            OK.
            Document list is returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_documents.get_a_list_of_documents_of_an_api(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_a_list_of_documents_of_an_api(
            api_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def get_a_document_of_an_api(
        self,
        api_id: str,
        document_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        This operation can be used to retrieve a particular document's metadata associated with an API.

        `X-WSO2-Tenant` header can be used to retrive a document of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's document, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        document_id : str
            Document Identifier

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK.
            Document returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_documents.get_a_document_of_an_api(
            api_id="apiId",
            document_id="documentId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_a_document_of_an_api(
            api_id,
            document_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def get_the_content_of_an_api_document(
        self,
        api_id: str,
        document_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to retrive the content of an API's document.

        The document can be of 3 types. In each cases responses are different.

        1. **Inline type**:
           The content of the document will be retrieved in `text/plain` content type
        2. **FILE type**:
           The file will be downloaded with the related content type (eg. `application/pdf`)
        3. **URL type**:
            The client will recieve the URL of the document as the Location header with the response with - `303 See Other`

        `X-WSO2-Tenant` header can be used to retrive the content of a document of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's document content, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        document_id : str
            Document Identifier

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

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
        client.api_documents.get_the_content_of_an_api_document(
            api_id="apiId",
            document_id="documentId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_the_content_of_an_api_document(
            api_id,
            document_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data


class AsyncApiDocumentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiDocumentsClient
        """
        return self._raw_client

    async def get_a_list_of_documents_of_an_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentList:
        """
        This operation can be used to retrive a list of documents belonging to an API by providing the id of the API.

        `X-WSO2-Tenant` header can be used to retrive documents of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's documents, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentList
            OK.
            Document list is returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_documents.get_a_list_of_documents_of_an_api(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_documents_of_an_api(
            api_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def get_a_document_of_an_api(
        self,
        api_id: str,
        document_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        This operation can be used to retrieve a particular document's metadata associated with an API.

        `X-WSO2-Tenant` header can be used to retrive a document of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's document, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        document_id : str
            Document Identifier

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK.
            Document returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_documents.get_a_document_of_an_api(
                api_id="apiId",
                document_id="documentId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_document_of_an_api(
            api_id,
            document_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def get_the_content_of_an_api_document(
        self,
        api_id: str,
        document_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to retrive the content of an API's document.

        The document can be of 3 types. In each cases responses are different.

        1. **Inline type**:
           The content of the document will be retrieved in `text/plain` content type
        2. **FILE type**:
           The file will be downloaded with the related content type (eg. `application/pdf`)
        3. **URL type**:
            The client will recieve the URL of the document as the Location header with the response with - `303 See Other`

        `X-WSO2-Tenant` header can be used to retrive the content of a document of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's document content, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        document_id : str
            Document Identifier

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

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
            await client.api_documents.get_the_content_of_an_api_document(
                api_id="apiId",
                document_id="documentId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_content_of_an_api_document(
            api_id,
            document_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data
