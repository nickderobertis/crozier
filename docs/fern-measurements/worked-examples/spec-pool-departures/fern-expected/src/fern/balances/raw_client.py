

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.asset_id import AssetId
from ..types.entry_id import EntryId
from ..types.get_balances_request_category import GetBalancesRequestCategory
from pydantic import ValidationError


class RawBalancesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_balances(
        self,
        *,
        height: int,
        asset: typing.Optional[AssetId] = None,
        after: typing.Optional[EntryId] = None,
        category: typing.Optional[GetBalancesRequestCategory] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        height : int

        asset : typing.Optional[AssetId]

        after : typing.Optional[EntryId]

        category : typing.Optional[GetBalancesRequestCategory]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "balances",
            method="GET",
            params={
                "height": height,
                "asset": asset,
                "after": after,
                "category": convert_and_respect_annotation_metadata(
                    object_=category, annotation=GetBalancesRequestCategory, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawBalancesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_balances(
        self,
        *,
        height: int,
        asset: typing.Optional[AssetId] = None,
        after: typing.Optional[EntryId] = None,
        category: typing.Optional[GetBalancesRequestCategory] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        height : int

        asset : typing.Optional[AssetId]

        after : typing.Optional[EntryId]

        category : typing.Optional[GetBalancesRequestCategory]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "balances",
            method="GET",
            params={
                "height": height,
                "asset": asset,
                "after": after,
                "category": convert_and_respect_annotation_metadata(
                    object_=category, annotation=GetBalancesRequestCategory, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
