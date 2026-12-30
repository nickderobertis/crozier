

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
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.subscription import Subscription
from ..types.subscription_list_resource import SubscriptionListResource
from ..types.user_subscription_with_links import UserSubscriptionWithLinks
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get(
        self,
        id: str,
        *,
        deleted: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserSubscriptionWithLinks]:
        """
        Return a single subscription. Only creator can access their subscriptions.

        Parameters
        ----------
        id : str
            ID of subscription to return

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserSubscriptionWithLinks]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/subscriptions/{encode_path_param(id)}",
            method="GET",
            params={
                "deleted": deleted,
                "pretty": pretty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def put(
        self,
        id_: str,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserSubscriptionWithLinks]:
        """
        Update an existing subscription.

        Parameters
        ----------
        id_ : str
            ID of subscription to return

        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserSubscriptionWithLinks]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/subscriptions/{encode_path_param(id_)}",
            method="PUT",
            params={
                "pretty": pretty,
            },
            json={
                "id": id,
                "created_at": created_at,
                "modified_at": modified_at,
                "created_by_admin": created_by_admin,
                "deleted": deleted,
                "created_by": created_by,
                "active": active,
                "starts_at": starts_at,
                "expires_at": expires_at,
                "title": title,
                "subscription": convert_and_respect_annotation_metadata(
                    object_=subscription, annotation=Subscription, direction="write"
                ),
                "userMetadatas": user_metadatas,
            },
            headers={
                "content-type": "application/json;charset=utf-8",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def delete(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserSubscriptionWithLinks]:
        """
        Mark a subscription as deleted.

        Parameters
        ----------
        id : str
            Subscription ID to delete

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserSubscriptionWithLinks]
            Subscription has been deleted.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/subscriptions/{encode_path_param(id)}",
            method="DELETE",
            params={
                "pretty": pretty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def get_all(
        self,
        *,
        before: typing.Optional[int] = None,
        after: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        started: typing.Optional[bool] = None,
        expired: typing.Optional[bool] = None,
        created_by: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        created_by_admin: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubscriptionListResource]:
        """
        Return the list of all registered subscriptions from the latest created to the earliest.

        Parameters
        ----------
        before : typing.Optional[int]
            Retrieve subscriptions created before given timestamp.

        after : typing.Optional[int]
            Retrieve subscriptions created after given timestamp.

        active : typing.Optional[bool]
            Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'not active' if 'false').

        started : typing.Optional[bool]
            Filter subscriptions whether they are started or not (returns all if missing, 'started' if 'true', 'not started' if 'false').

        expired : typing.Optional[bool]
            Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').

        created_by : typing.Optional[str]
            Filter subscriptions by creator's identifier

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

        created_by_admin : typing.Optional[bool]
            Filter subscriptions whether they have been created by admin or not (returns all if missing, 'created_by_admin' if 'true', 'not created_by_admin' if 'false').

        pretty : typing.Optional[bool]
            Pretty print

        page : typing.Optional[int]
            Page ID

        size : typing.Optional[int]
            Page Size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubscriptionListResource]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/subscriptions",
            method="GET",
            params={
                "before": before,
                "after": after,
                "active": active,
                "started": started,
                "expired": expired,
                "created-by": created_by,
                "deleted": deleted,
                "created-by-admin": created_by_admin,
                "pretty": pretty,
                "page": page,
                "size": size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionListResource,
                    parse_obj_as(
                        type_=SubscriptionListResource,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def post(
        self,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserSubscriptionWithLinks]:
        """
        Register a subscription for further notification.

        Parameters
        ----------
        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserSubscriptionWithLinks]
            Subscription has been registered
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/subscriptions",
            method="POST",
            params={
                "pretty": pretty,
            },
            json={
                "id": id,
                "created_at": created_at,
                "modified_at": modified_at,
                "created_by_admin": created_by_admin,
                "deleted": deleted,
                "created_by": created_by,
                "active": active,
                "starts_at": starts_at,
                "expires_at": expires_at,
                "title": title,
                "subscription": convert_and_respect_annotation_metadata(
                    object_=subscription, annotation=Subscription, direction="write"
                ),
                "userMetadatas": user_metadatas,
            },
            headers={
                "content-type": "application/json;charset=utf-8",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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


class AsyncRawAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get(
        self,
        id: str,
        *,
        deleted: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserSubscriptionWithLinks]:
        """
        Return a single subscription. Only creator can access their subscriptions.

        Parameters
        ----------
        id : str
            ID of subscription to return

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserSubscriptionWithLinks]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/subscriptions/{encode_path_param(id)}",
            method="GET",
            params={
                "deleted": deleted,
                "pretty": pretty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def put(
        self,
        id_: str,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserSubscriptionWithLinks]:
        """
        Update an existing subscription.

        Parameters
        ----------
        id_ : str
            ID of subscription to return

        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserSubscriptionWithLinks]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/subscriptions/{encode_path_param(id_)}",
            method="PUT",
            params={
                "pretty": pretty,
            },
            json={
                "id": id,
                "created_at": created_at,
                "modified_at": modified_at,
                "created_by_admin": created_by_admin,
                "deleted": deleted,
                "created_by": created_by,
                "active": active,
                "starts_at": starts_at,
                "expires_at": expires_at,
                "title": title,
                "subscription": convert_and_respect_annotation_metadata(
                    object_=subscription, annotation=Subscription, direction="write"
                ),
                "userMetadatas": user_metadatas,
            },
            headers={
                "content-type": "application/json;charset=utf-8",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def delete(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserSubscriptionWithLinks]:
        """
        Mark a subscription as deleted.

        Parameters
        ----------
        id : str
            Subscription ID to delete

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserSubscriptionWithLinks]
            Subscription has been deleted.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/subscriptions/{encode_path_param(id)}",
            method="DELETE",
            params={
                "pretty": pretty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def get_all(
        self,
        *,
        before: typing.Optional[int] = None,
        after: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        started: typing.Optional[bool] = None,
        expired: typing.Optional[bool] = None,
        created_by: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        created_by_admin: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubscriptionListResource]:
        """
        Return the list of all registered subscriptions from the latest created to the earliest.

        Parameters
        ----------
        before : typing.Optional[int]
            Retrieve subscriptions created before given timestamp.

        after : typing.Optional[int]
            Retrieve subscriptions created after given timestamp.

        active : typing.Optional[bool]
            Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'not active' if 'false').

        started : typing.Optional[bool]
            Filter subscriptions whether they are started or not (returns all if missing, 'started' if 'true', 'not started' if 'false').

        expired : typing.Optional[bool]
            Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').

        created_by : typing.Optional[str]
            Filter subscriptions by creator's identifier

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

        created_by_admin : typing.Optional[bool]
            Filter subscriptions whether they have been created by admin or not (returns all if missing, 'created_by_admin' if 'true', 'not created_by_admin' if 'false').

        pretty : typing.Optional[bool]
            Pretty print

        page : typing.Optional[int]
            Page ID

        size : typing.Optional[int]
            Page Size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubscriptionListResource]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/subscriptions",
            method="GET",
            params={
                "before": before,
                "after": after,
                "active": active,
                "started": started,
                "expired": expired,
                "created-by": created_by,
                "deleted": deleted,
                "created-by-admin": created_by_admin,
                "pretty": pretty,
                "page": page,
                "size": size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionListResource,
                    parse_obj_as(
                        type_=SubscriptionListResource,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def post(
        self,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserSubscriptionWithLinks]:
        """
        Register a subscription for further notification.

        Parameters
        ----------
        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserSubscriptionWithLinks]
            Subscription has been registered
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/subscriptions",
            method="POST",
            params={
                "pretty": pretty,
            },
            json={
                "id": id,
                "created_at": created_at,
                "modified_at": modified_at,
                "created_by_admin": created_by_admin,
                "deleted": deleted,
                "created_by": created_by,
                "active": active,
                "starts_at": starts_at,
                "expires_at": expires_at,
                "title": title,
                "subscription": convert_and_respect_annotation_metadata(
                    object_=subscription, annotation=Subscription, direction="write"
                ),
                "userMetadatas": user_metadatas,
            },
            headers={
                "content-type": "application/json;charset=utf-8",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserSubscriptionWithLinks,
                    parse_obj_as(
                        type_=UserSubscriptionWithLinks,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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
