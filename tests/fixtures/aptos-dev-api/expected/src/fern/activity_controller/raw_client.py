

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..types.activities import Activities
from ..types.activity_sort import ActivitySort
from ..types.address import Address
from ..types.aptos_error import AptosError
from ..types.user_activity_type import UserActivityType
from pydantic import ValidationError


class RawActivityControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_activities_by_user(
        self,
        *,
        type: typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]] = None,
        user: typing.Optional[typing.Union[Address, typing.Sequence[Address]]] = None,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[ActivitySort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Activities]:
        """
        Returns activities by user

        Parameters
        ----------
        type : typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]]
            Activity type

        user : typing.Optional[typing.Union[Address, typing.Sequence[Address]]]
            Addresses of the users

        from_ : typing.Optional[dt.datetime]
            Lower time border of data

        to : typing.Optional[dt.datetime]
            Upper time border of data

        size : typing.Optional[int]
            The number of items to return

        sort : typing.Optional[ActivitySort]
            Sorting by data update time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Activities]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "activities/byUser",
            method="GET",
            params={
                "type": type,
                "user": user,
                "from": serialize_datetime(from_) if from_ is not None else None,
                "to": serialize_datetime(to) if to is not None else None,
                "size": size,
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Activities,
                    parse_obj_as(
                        type_=Activities,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AptosError,
                        parse_obj_as(
                            type_=AptosError,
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


class AsyncRawActivityControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_activities_by_user(
        self,
        *,
        type: typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]] = None,
        user: typing.Optional[typing.Union[Address, typing.Sequence[Address]]] = None,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[ActivitySort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Activities]:
        """
        Returns activities by user

        Parameters
        ----------
        type : typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]]
            Activity type

        user : typing.Optional[typing.Union[Address, typing.Sequence[Address]]]
            Addresses of the users

        from_ : typing.Optional[dt.datetime]
            Lower time border of data

        to : typing.Optional[dt.datetime]
            Upper time border of data

        size : typing.Optional[int]
            The number of items to return

        sort : typing.Optional[ActivitySort]
            Sorting by data update time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Activities]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "activities/byUser",
            method="GET",
            params={
                "type": type,
                "user": user,
                "from": serialize_datetime(from_) if from_ is not None else None,
                "to": serialize_datetime(to) if to is not None else None,
                "size": size,
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Activities,
                    parse_obj_as(
                        type_=Activities,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AptosError,
                        parse_obj_as(
                            type_=AptosError,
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
