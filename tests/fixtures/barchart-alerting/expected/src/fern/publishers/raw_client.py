

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from .types.get_alert_publishers_default_alert_system_user_id_response_item import (
    GetAlertPublishersDefaultAlertSystemUserIdResponseItem,
)
from .types.get_alert_publishers_response_item import GetAlertPublishersResponseItem
from .types.put_alert_publishers_default_alert_system_user_id_publisher_type_id_request_body_item import (
    PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem,
)
from .types.put_alert_publishers_default_alert_system_user_id_publisher_type_id_response_item import (
    PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPublishersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_publisher_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetAlertPublishersResponseItem]]:
        """
        Retrieves a list of publishers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetAlertPublishersResponseItem]]
            A JSON document containing an array of publisher types, conforming to the publisher-type schema.
        """
        _response = self._client_wrapper.httpx_client.request(
            "alert/publishers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetAlertPublishersResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetAlertPublishersResponseItem],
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

    def retrieve_publisher_type_defaults_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]]:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]]
            A JSON document, containing an array of publisher-type-default objects.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alert/publishers/default/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem],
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

    def save_publisher_type_defaults_for_user(
        self,
        alert_system: str,
        user_id: str,
        publisher_type_id: int,
        *,
        request: typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]]:
        """
        Updates default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        publisher_type_id : int
            The publisher type to change.

        request : typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]]
            A JSON document, containing the updated publisher-type-default
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alert/publishers/default/{encode_path_param(alert_system)}/{encode_path_param(user_id)}/{encode_path_param(publisher_type_id)}",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request,
                annotation=typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem],
                direction="write",
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem],
                    parse_obj_as(
                        type_=typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem],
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


class AsyncRawPublishersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_publisher_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetAlertPublishersResponseItem]]:
        """
        Retrieves a list of publishers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetAlertPublishersResponseItem]]
            A JSON document containing an array of publisher types, conforming to the publisher-type schema.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alert/publishers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetAlertPublishersResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetAlertPublishersResponseItem],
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

    async def retrieve_publisher_type_defaults_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]]:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]]
            A JSON document, containing an array of publisher-type-default objects.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alert/publishers/default/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem],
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

    async def save_publisher_type_defaults_for_user(
        self,
        alert_system: str,
        user_id: str,
        publisher_type_id: int,
        *,
        request: typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]]:
        """
        Updates default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        publisher_type_id : int
            The publisher type to change.

        request : typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]]
            A JSON document, containing the updated publisher-type-default
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alert/publishers/default/{encode_path_param(alert_system)}/{encode_path_param(user_id)}/{encode_path_param(publisher_type_id)}",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request,
                annotation=typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem],
                direction="write",
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem],
                    parse_obj_as(
                        type_=typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem],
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
