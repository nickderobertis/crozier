

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.id_read_only import IdReadOnly
from ..types.response_default_resource import ResponseDefaultResource
from ..types.time_created import TimeCreated
from ..types.time_updated import TimeUpdated
from ..types.url import Url
from ..types.user import User
from .types.get_users_response import GetUsersResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_users(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        email: typing.Optional[str] = None,
        first_name: typing.Optional[str] = None,
        last_name: typing.Optional[str] = None,
        is_admin: typing.Optional[bool] = None,
        is_locked: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetUsersResponse]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        email : typing.Optional[str]
            Filter on the email address.

        first_name : typing.Optional[str]
            Filter on the first name.

        last_name : typing.Optional[str]
            Filter on the last name.

        is_admin : typing.Optional[bool]
            Filter on the administrator status.

        is_locked : typing.Optional[bool]
            Filter on the locked status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetUsersResponse]
            A JSON object containing a list of users
        """
        _response = self._client_wrapper.httpx_client.request(
            "users",
            method="GET",
            params={
                "after": serialize_datetime(after) if after is not None else None,
                "after_id": after_id,
                "before": before,
                "before_id": before_id,
                "from": from_,
                "from_id": from_id,
                "id_only": id_only,
                "limit": limit,
                "populate": populate,
                "results_only": results_only,
                "select": select,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "time_updated": time_updated,
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "is_admin": is_admin,
                "is_locked": is_locked,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetUsersResponse,
                    parse_obj_as(
                        type_=GetUsersResponse,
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

    def add_user(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        is_locked: typing.Optional[bool] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeCreated] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        email : typing.Optional[str]
            Email address

        first_name : typing.Optional[str]
            First name

        id : typing.Optional[IdReadOnly]

        is_admin : typing.Optional[bool]
            Whether or not this is an administrator.

        is_locked : typing.Optional[bool]
            Whether or not this user is locked and can't change the password.

        last_name : typing.Optional[str]
            Last name

        password : typing.Optional[str]
            Password of the user

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeCreated]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the newly added resource
        """
        _response = self._client_wrapper.httpx_client.request(
            "users",
            method="POST",
            json={
                "email": email,
                "first_name": first_name,
                "id": id,
                "is_admin": is_admin,
                "is_locked": is_locked,
                "last_name": last_name,
                "password": password,
                "time_created": time_created,
                "time_updated": time_updated,
                "url": url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    def get_user_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[User]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            A JSON object containing the user
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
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

    def update_user(
        self,
        id_: str,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        is_locked: typing.Optional[bool] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeCreated] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        id_ : str
            Unique identifier

        email : typing.Optional[str]
            Email address

        first_name : typing.Optional[str]
            First name

        id : typing.Optional[IdReadOnly]

        is_admin : typing.Optional[bool]
            Whether or not this is an administrator.

        is_locked : typing.Optional[bool]
            Whether or not this user is locked and can't change the password.

        last_name : typing.Optional[str]
            Last name

        password : typing.Optional[str]
            Password of the user

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeCreated]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id_)}",
            method="PUT",
            json={
                "email": email,
                "first_name": first_name,
                "id": id,
                "is_admin": is_admin,
                "is_locked": is_locked,
                "last_name": last_name,
                "password": password,
                "time_created": time_created,
                "time_updated": time_updated,
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    def delete_user(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the deleted resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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


class AsyncRawUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_users(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        email: typing.Optional[str] = None,
        first_name: typing.Optional[str] = None,
        last_name: typing.Optional[str] = None,
        is_admin: typing.Optional[bool] = None,
        is_locked: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetUsersResponse]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        email : typing.Optional[str]
            Filter on the email address.

        first_name : typing.Optional[str]
            Filter on the first name.

        last_name : typing.Optional[str]
            Filter on the last name.

        is_admin : typing.Optional[bool]
            Filter on the administrator status.

        is_locked : typing.Optional[bool]
            Filter on the locked status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetUsersResponse]
            A JSON object containing a list of users
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users",
            method="GET",
            params={
                "after": serialize_datetime(after) if after is not None else None,
                "after_id": after_id,
                "before": before,
                "before_id": before_id,
                "from": from_,
                "from_id": from_id,
                "id_only": id_only,
                "limit": limit,
                "populate": populate,
                "results_only": results_only,
                "select": select,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "time_updated": time_updated,
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "is_admin": is_admin,
                "is_locked": is_locked,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetUsersResponse,
                    parse_obj_as(
                        type_=GetUsersResponse,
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

    async def add_user(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        is_locked: typing.Optional[bool] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeCreated] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        email : typing.Optional[str]
            Email address

        first_name : typing.Optional[str]
            First name

        id : typing.Optional[IdReadOnly]

        is_admin : typing.Optional[bool]
            Whether or not this is an administrator.

        is_locked : typing.Optional[bool]
            Whether or not this user is locked and can't change the password.

        last_name : typing.Optional[str]
            Last name

        password : typing.Optional[str]
            Password of the user

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeCreated]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the newly added resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users",
            method="POST",
            json={
                "email": email,
                "first_name": first_name,
                "id": id,
                "is_admin": is_admin,
                "is_locked": is_locked,
                "last_name": last_name,
                "password": password,
                "time_created": time_created,
                "time_updated": time_updated,
                "url": url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    async def get_user_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            A JSON object containing the user
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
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

    async def update_user(
        self,
        id_: str,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        is_locked: typing.Optional[bool] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeCreated] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        id_ : str
            Unique identifier

        email : typing.Optional[str]
            Email address

        first_name : typing.Optional[str]
            First name

        id : typing.Optional[IdReadOnly]

        is_admin : typing.Optional[bool]
            Whether or not this is an administrator.

        is_locked : typing.Optional[bool]
            Whether or not this user is locked and can't change the password.

        last_name : typing.Optional[str]
            Last name

        password : typing.Optional[str]
            Password of the user

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeCreated]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id_)}",
            method="PUT",
            json={
                "email": email,
                "first_name": first_name,
                "id": id,
                "is_admin": is_admin,
                "is_locked": is_locked,
                "last_name": last_name,
                "password": password,
                "time_created": time_created,
                "time_updated": time_updated,
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    async def delete_user(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Can only be used by an **administrative** user.

        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the deleted resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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
