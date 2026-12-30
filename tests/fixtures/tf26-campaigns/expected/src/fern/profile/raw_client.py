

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.component import Component
from ..types.notification_settings_out import NotificationSettingsOut
from ..types.profile_out import ProfileOut
from ..types.saved_view_out import SavedViewOut
from ..types.stats_out import StatsOut
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[ProfileOut]:
        """
        This user's preferences. Empty defaults when they have not answered yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProfileOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/profile",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProfileOut,
                    parse_obj_as(
                        type_=ProfileOut,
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

    def put_profile(
        self,
        *,
        persona: typing.Optional[str] = OMIT,
        banks: typing.Optional[typing.Sequence[str]] = OMIT,
        families: typing.Optional[typing.Sequence[str]] = OMIT,
        typical_amount: typing.Optional[float] = OMIT,
        typical_term_months: typing.Optional[int] = OMIT,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProfileOut]:
        """
        Write the profile. A partial body updates only the fields it carries.

        PUT rather than PATCH is a small lie about semantics, and a deliberate one:
        the interview arrives in pieces as the agent asks questions, and requiring
        the client to send the whole profile every time would mean a dropped answer
        silently erases an earlier one.

        Parameters
        ----------
        persona : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]

        families : typing.Optional[typing.Sequence[str]]

        typical_amount : typing.Optional[float]

        typical_term_months : typing.Optional[int]

        answers : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProfileOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/profile",
            method="PUT",
            json={
                "persona": persona,
                "banks": banks,
                "families": families,
                "typical_amount": typical_amount,
                "typical_term_months": typical_term_months,
                "answers": answers,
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
                    ProfileOut,
                    parse_obj_as(
                        type_=ProfileOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_notification_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NotificationSettingsOut]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NotificationSettingsOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/settings/notifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationSettingsOut,
                    parse_obj_as(
                        type_=NotificationSettingsOut,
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

    def put_notification_settings(
        self,
        *,
        notification_email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NotificationSettingsOut]:
        """
        Parameters
        ----------
        notification_email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NotificationSettingsOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/settings/notifications",
            method="PUT",
            json={
                "notification_email": notification_email,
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
                    NotificationSettingsOut,
                    parse_obj_as(
                        type_=NotificationSettingsOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[StatsOut]:
        """
        This user's own usage, for the profile overview.

        Eight counts and two timestamps, all from tables that already exist. Written
        as separate queries rather than one join with conditional aggregates: they hit
        four unrelated tables, each count is an index-only scan, and a single clever
        statement here would be harder to read than the page it feeds.

        Message counts go through the session join rather than a `user_id` on
        `chat_messages`, because there is no such column -- a message belongs to a
        conversation, and the conversation belongs to the user. That is the right
        shape; it just means these two counts are the only ones with a subquery.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StatsOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatsOut,
                    parse_obj_as(
                        type_=StatsOut,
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

    def list_views(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SavedViewOut]]:
        """
        Every dashboard this user kept, newest first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SavedViewOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/views",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SavedViewOut],
                    parse_obj_as(
                        type_=typing.List[SavedViewOut],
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

    def put_view(
        self,
        slug_path_param: str,
        *,
        slug: str,
        title: str,
        components: typing.Optional[typing.Sequence[Component]] = OMIT,
        generated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SavedViewOut]:
        """
        Create or replace a saved dashboard.

        Component types are not checked against a catalog here. The catalog lives in
        the frontend, and duplicating it in Python would guarantee the two drift;
        an unknown type renders as a visible placeholder tile instead -- which
        matters, because the AI Overview page writes this JSON and a model will
        eventually name a component that does not exist.

        Parameters
        ----------
        slug_path_param : str

        slug : str

        title : str

        components : typing.Optional[typing.Sequence[Component]]

        generated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SavedViewOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/views/{encode_path_param(slug_path_param)}",
            method="PUT",
            json={
                "slug": slug,
                "title": title,
                "components": convert_and_respect_annotation_metadata(
                    object_=components, annotation=typing.Sequence[Component], direction="write"
                ),
                "generated": generated,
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
                    SavedViewOut,
                    parse_obj_as(
                        type_=SavedViewOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete_view(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/views/{encode_path_param(slug)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProfileOut]:
        """
        This user's preferences. Empty defaults when they have not answered yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProfileOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/profile",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProfileOut,
                    parse_obj_as(
                        type_=ProfileOut,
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

    async def put_profile(
        self,
        *,
        persona: typing.Optional[str] = OMIT,
        banks: typing.Optional[typing.Sequence[str]] = OMIT,
        families: typing.Optional[typing.Sequence[str]] = OMIT,
        typical_amount: typing.Optional[float] = OMIT,
        typical_term_months: typing.Optional[int] = OMIT,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProfileOut]:
        """
        Write the profile. A partial body updates only the fields it carries.

        PUT rather than PATCH is a small lie about semantics, and a deliberate one:
        the interview arrives in pieces as the agent asks questions, and requiring
        the client to send the whole profile every time would mean a dropped answer
        silently erases an earlier one.

        Parameters
        ----------
        persona : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]

        families : typing.Optional[typing.Sequence[str]]

        typical_amount : typing.Optional[float]

        typical_term_months : typing.Optional[int]

        answers : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProfileOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/profile",
            method="PUT",
            json={
                "persona": persona,
                "banks": banks,
                "families": families,
                "typical_amount": typical_amount,
                "typical_term_months": typical_term_months,
                "answers": answers,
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
                    ProfileOut,
                    parse_obj_as(
                        type_=ProfileOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_notification_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NotificationSettingsOut]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NotificationSettingsOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/settings/notifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationSettingsOut,
                    parse_obj_as(
                        type_=NotificationSettingsOut,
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

    async def put_notification_settings(
        self,
        *,
        notification_email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NotificationSettingsOut]:
        """
        Parameters
        ----------
        notification_email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NotificationSettingsOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/settings/notifications",
            method="PUT",
            json={
                "notification_email": notification_email,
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
                    NotificationSettingsOut,
                    parse_obj_as(
                        type_=NotificationSettingsOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[StatsOut]:
        """
        This user's own usage, for the profile overview.

        Eight counts and two timestamps, all from tables that already exist. Written
        as separate queries rather than one join with conditional aggregates: they hit
        four unrelated tables, each count is an index-only scan, and a single clever
        statement here would be harder to read than the page it feeds.

        Message counts go through the session join rather than a `user_id` on
        `chat_messages`, because there is no such column -- a message belongs to a
        conversation, and the conversation belongs to the user. That is the right
        shape; it just means these two counts are the only ones with a subquery.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StatsOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatsOut,
                    parse_obj_as(
                        type_=StatsOut,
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

    async def list_views(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SavedViewOut]]:
        """
        Every dashboard this user kept, newest first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SavedViewOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/views",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SavedViewOut],
                    parse_obj_as(
                        type_=typing.List[SavedViewOut],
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

    async def put_view(
        self,
        slug_path_param: str,
        *,
        slug: str,
        title: str,
        components: typing.Optional[typing.Sequence[Component]] = OMIT,
        generated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SavedViewOut]:
        """
        Create or replace a saved dashboard.

        Component types are not checked against a catalog here. The catalog lives in
        the frontend, and duplicating it in Python would guarantee the two drift;
        an unknown type renders as a visible placeholder tile instead -- which
        matters, because the AI Overview page writes this JSON and a model will
        eventually name a component that does not exist.

        Parameters
        ----------
        slug_path_param : str

        slug : str

        title : str

        components : typing.Optional[typing.Sequence[Component]]

        generated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SavedViewOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/views/{encode_path_param(slug_path_param)}",
            method="PUT",
            json={
                "slug": slug,
                "title": title,
                "components": convert_and_respect_annotation_metadata(
                    object_=components, annotation=typing.Sequence[Component], direction="write"
                ),
                "generated": generated,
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
                    SavedViewOut,
                    parse_obj_as(
                        type_=SavedViewOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete_view(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/views/{encode_path_param(slug)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
