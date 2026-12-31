

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_acceptable_error import NotAcceptableError
from ..types.error import Error
from ..types.search_result_list import SearchResultList
from pydantic import ValidationError


class RawUnifiedSearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_search_ap_is_and_api_documents_by_content(
        self,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchResultList]:
        """
        This operation provides you a list of available APIs and API Documents qualifying the given keyword match.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        query : typing.Optional[str]
            **Search**.

            You can search by using providing the search term in the query parameters.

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
        HttpResponse[SearchResultList]
            OK.
            List of qualifying APIs and docs is returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            "search",
            method="GET",
            params={
                "organizationId": organization_id,
                "limit": limit,
                "offset": offset,
                "query": query,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResultList,
                    parse_obj_as(
                        type_=SearchResultList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawUnifiedSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_search_ap_is_and_api_documents_by_content(
        self,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchResultList]:
        """
        This operation provides you a list of available APIs and API Documents qualifying the given keyword match.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        query : typing.Optional[str]
            **Search**.

            You can search by using providing the search term in the query parameters.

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
        AsyncHttpResponse[SearchResultList]
            OK.
            List of qualifying APIs and docs is returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "search",
            method="GET",
            params={
                "organizationId": organization_id,
                "limit": limit,
                "offset": offset,
                "query": query,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResultList,
                    parse_obj_as(
                        type_=SearchResultList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
