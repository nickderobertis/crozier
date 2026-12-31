

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.users import Users
from ..types.users_avatar import UsersAvatar
from ..types.users_role import UsersRole
from ..types.users_status import UsersStatus
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.accept_invite_response import AcceptInviteResponse
from .types.create_user_response import CreateUserResponse
from .types.get_me_response import GetMeResponse
from .types.get_user_response import GetUserResponse
from .types.get_users_response import GetUsersResponse
from .types.invite_response import InviteResponse
from .types.update_me_response import UpdateMeResponse
from .types.update_user_response import UpdateUserResponse
from .types.update_users_response import UpdateUsersResponse


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def get_users(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUsersResponse:
        """
        List the users.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsersResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.get_users()
        """
        _response = self._raw_client.get_users(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def create_user(
        self,
        *,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        avatar: typing.Optional[UsersAvatar] = OMIT,
        language: typing.Optional[str] = OMIT,
        tfa_secret: typing.Optional[str] = OMIT,
        status: typing.Optional[UsersStatus] = OMIT,
        role: typing.Optional[UsersRole] = OMIT,
        token: typing.Optional[str] = OMIT,
        last_access: typing.Optional[dt.datetime] = OMIT,
        last_page: typing.Optional[str] = OMIT,
        provider: typing.Optional[str] = OMIT,
        external_identifier: typing.Optional[str] = OMIT,
        auth_data: typing.Optional[typing.Any] = OMIT,
        email_notifications: typing.Optional[bool] = OMIT,
        appearance: typing.Optional[str] = OMIT,
        theme_dark: typing.Optional[str] = OMIT,
        theme_light: typing.Optional[str] = OMIT,
        theme_light_overrides: typing.Optional[typing.Any] = OMIT,
        theme_dark_overrides: typing.Optional[typing.Any] = OMIT,
        text_direction: typing.Optional[str] = OMIT,
        policies: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUserResponse:
        """
        Create a new user.

        Parameters
        ----------
        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the user.

        first_name : typing.Optional[str]
            First name of the user.

        last_name : typing.Optional[str]
            Last name of the user.

        email : typing.Optional[str]
            Unique email address for the user.

        password : typing.Optional[str]
            Password of the user.

        location : typing.Optional[str]
            The user's location.

        title : typing.Optional[str]
            The user's title.

        description : typing.Optional[str]
            The user's description.

        tags : typing.Optional[typing.Sequence[str]]
            The user's tags.

        avatar : typing.Optional[UsersAvatar]
            The user's avatar.

        language : typing.Optional[str]
            The user's language used in Directus.

        tfa_secret : typing.Optional[str]
            The 2FA secret string that's used to generate one time passwords.

        status : typing.Optional[UsersStatus]
            Status of the user.

        role : typing.Optional[UsersRole]
            Unique identifier of the role of this user.

        token : typing.Optional[str]
            Static token for the user.

        last_access : typing.Optional[dt.datetime]
            When this user used the API last.

        last_page : typing.Optional[str]
            Last page that the user was on.

        provider : typing.Optional[str]

        external_identifier : typing.Optional[str]

        auth_data : typing.Optional[typing.Any]

        email_notifications : typing.Optional[bool]

        appearance : typing.Optional[str]

        theme_dark : typing.Optional[str]

        theme_light : typing.Optional[str]

        theme_light_overrides : typing.Optional[typing.Any]

        theme_dark_overrides : typing.Optional[typing.Any]

        text_direction : typing.Optional[str]

        policies : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUserResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.create_user()
        """
        _response = self._raw_client.create_user(
            meta=meta,
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
            location=location,
            title=title,
            description=description,
            tags=tags,
            avatar=avatar,
            language=language,
            tfa_secret=tfa_secret,
            status=status,
            role=role,
            token=token,
            last_access=last_access,
            last_page=last_page,
            provider=provider,
            external_identifier=external_identifier,
            auth_data=auth_data,
            email_notifications=email_notifications,
            appearance=appearance,
            theme_dark=theme_dark,
            theme_light=theme_light,
            theme_light_overrides=theme_light_overrides,
            theme_dark_overrides=theme_dark_overrides,
            text_direction=text_direction,
            policies=policies,
            request_options=request_options,
        )
        return _response.data

    def delete_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing users.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.delete_users()
        """
        _response = self._raw_client.delete_users(request_options=request_options)
        return _response.data

    def update_users(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Users] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateUsersResponse:
        """
        Update multiple users at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        data : typing.Optional[Users]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateUsersResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.update_users()
        """
        _response = self._raw_client.update_users(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    def get_user(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUserResponse:
        """
        Retrieve a single user by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.get_user(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_user(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing user

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.delete_user(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_user(id, request_options=request_options)
        return _response.data

    def update_user(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        avatar: typing.Optional[UsersAvatar] = OMIT,
        language: typing.Optional[str] = OMIT,
        tfa_secret: typing.Optional[str] = OMIT,
        status: typing.Optional[UsersStatus] = OMIT,
        role: typing.Optional[UsersRole] = OMIT,
        token: typing.Optional[str] = OMIT,
        last_access: typing.Optional[dt.datetime] = OMIT,
        last_page: typing.Optional[str] = OMIT,
        provider: typing.Optional[str] = OMIT,
        external_identifier: typing.Optional[str] = OMIT,
        auth_data: typing.Optional[typing.Any] = OMIT,
        email_notifications: typing.Optional[bool] = OMIT,
        appearance: typing.Optional[str] = OMIT,
        theme_dark: typing.Optional[str] = OMIT,
        theme_light: typing.Optional[str] = OMIT,
        theme_light_overrides: typing.Optional[typing.Any] = OMIT,
        theme_dark_overrides: typing.Optional[typing.Any] = OMIT,
        text_direction: typing.Optional[str] = OMIT,
        policies: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateUserResponse:
        """
        Update an existing user

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the user.

        first_name : typing.Optional[str]
            First name of the user.

        last_name : typing.Optional[str]
            Last name of the user.

        email : typing.Optional[str]
            Unique email address for the user.

        password : typing.Optional[str]
            Password of the user.

        location : typing.Optional[str]
            The user's location.

        title : typing.Optional[str]
            The user's title.

        description : typing.Optional[str]
            The user's description.

        tags : typing.Optional[typing.Sequence[str]]
            The user's tags.

        avatar : typing.Optional[UsersAvatar]
            The user's avatar.

        language : typing.Optional[str]
            The user's language used in Directus.

        tfa_secret : typing.Optional[str]
            The 2FA secret string that's used to generate one time passwords.

        status : typing.Optional[UsersStatus]
            Status of the user.

        role : typing.Optional[UsersRole]
            Unique identifier of the role of this user.

        token : typing.Optional[str]
            Static token for the user.

        last_access : typing.Optional[dt.datetime]
            When this user used the API last.

        last_page : typing.Optional[str]
            Last page that the user was on.

        provider : typing.Optional[str]

        external_identifier : typing.Optional[str]

        auth_data : typing.Optional[typing.Any]

        email_notifications : typing.Optional[bool]

        appearance : typing.Optional[str]

        theme_dark : typing.Optional[str]

        theme_light : typing.Optional[str]

        theme_light_overrides : typing.Optional[typing.Any]

        theme_dark_overrides : typing.Optional[typing.Any]

        text_direction : typing.Optional[str]

        policies : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateUserResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.update_user(
            id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_user(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
            location=location,
            title=title,
            description=description,
            tags=tags,
            avatar=avatar,
            language=language,
            tfa_secret=tfa_secret,
            status=status,
            role=role,
            token=token,
            last_access=last_access,
            last_page=last_page,
            provider=provider,
            external_identifier=external_identifier,
            auth_data=auth_data,
            email_notifications=email_notifications,
            appearance=appearance,
            theme_dark=theme_dark,
            theme_light=theme_light,
            theme_light_overrides=theme_light_overrides,
            theme_dark_overrides=theme_dark_overrides,
            text_direction=text_direction,
            policies=policies,
            request_options=request_options,
        )
        return _response.data

    def invite(
        self, *, email: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteResponse:
        """
        Invites one or more users to this project. It creates a user with an invited status, and then sends an email to the user with instructions on how to activate their account.

        Parameters
        ----------
        email : typing.Optional[str]
            Email address or array of email addresses of the to-be-invited user(s).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.invite()
        """
        _response = self._raw_client.invite(email=email, request_options=request_options)
        return _response.data

    def accept_invite(
        self,
        *,
        token: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AcceptInviteResponse:
        """
        Accepts and enables an invited user using a JWT invitation token.

        Parameters
        ----------
        token : typing.Optional[str]
            Accept invite token.

        password : typing.Optional[str]
            Password of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AcceptInviteResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.accept_invite()
        """
        _response = self._raw_client.accept_invite(token=token, password=password, request_options=request_options)
        return _response.data

    def get_me(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMeResponse:
        """
        Retrieve the currently authenticated user.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMeResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.get_me()
        """
        _response = self._raw_client.get_me(fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def update_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UpdateMeResponse:
        """
        Update the currently authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateMeResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.update_me()
        """
        _response = self._raw_client.update_me(request_options=request_options)
        return _response.data

    def update_last_used_page_me(
        self, *, last_page: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates the last used page field of the currently authenticated user. This is used internally to be able to open the Directus admin app from the last page you used.

        Parameters
        ----------
        last_page : typing.Optional[str]
            Path of the page you used last.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.update_last_used_page_me()
        """
        _response = self._raw_client.update_last_used_page_me(last_page=last_page, request_options=request_options)
        return _response.data

    def me_tfa_enable(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Enables two-factor authentication for the currently authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.me_tfa_enable()
        """
        _response = self._raw_client.me_tfa_enable(request_options=request_options)
        return _response.data

    def me_tfa_disable(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Disables two-factor authentication for the currently authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.me_tfa_disable()
        """
        _response = self._raw_client.me_tfa_disable(request_options=request_options)
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def get_users(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUsersResponse:
        """
        List the users.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsersResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.get_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def create_user(
        self,
        *,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        avatar: typing.Optional[UsersAvatar] = OMIT,
        language: typing.Optional[str] = OMIT,
        tfa_secret: typing.Optional[str] = OMIT,
        status: typing.Optional[UsersStatus] = OMIT,
        role: typing.Optional[UsersRole] = OMIT,
        token: typing.Optional[str] = OMIT,
        last_access: typing.Optional[dt.datetime] = OMIT,
        last_page: typing.Optional[str] = OMIT,
        provider: typing.Optional[str] = OMIT,
        external_identifier: typing.Optional[str] = OMIT,
        auth_data: typing.Optional[typing.Any] = OMIT,
        email_notifications: typing.Optional[bool] = OMIT,
        appearance: typing.Optional[str] = OMIT,
        theme_dark: typing.Optional[str] = OMIT,
        theme_light: typing.Optional[str] = OMIT,
        theme_light_overrides: typing.Optional[typing.Any] = OMIT,
        theme_dark_overrides: typing.Optional[typing.Any] = OMIT,
        text_direction: typing.Optional[str] = OMIT,
        policies: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUserResponse:
        """
        Create a new user.

        Parameters
        ----------
        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the user.

        first_name : typing.Optional[str]
            First name of the user.

        last_name : typing.Optional[str]
            Last name of the user.

        email : typing.Optional[str]
            Unique email address for the user.

        password : typing.Optional[str]
            Password of the user.

        location : typing.Optional[str]
            The user's location.

        title : typing.Optional[str]
            The user's title.

        description : typing.Optional[str]
            The user's description.

        tags : typing.Optional[typing.Sequence[str]]
            The user's tags.

        avatar : typing.Optional[UsersAvatar]
            The user's avatar.

        language : typing.Optional[str]
            The user's language used in Directus.

        tfa_secret : typing.Optional[str]
            The 2FA secret string that's used to generate one time passwords.

        status : typing.Optional[UsersStatus]
            Status of the user.

        role : typing.Optional[UsersRole]
            Unique identifier of the role of this user.

        token : typing.Optional[str]
            Static token for the user.

        last_access : typing.Optional[dt.datetime]
            When this user used the API last.

        last_page : typing.Optional[str]
            Last page that the user was on.

        provider : typing.Optional[str]

        external_identifier : typing.Optional[str]

        auth_data : typing.Optional[typing.Any]

        email_notifications : typing.Optional[bool]

        appearance : typing.Optional[str]

        theme_dark : typing.Optional[str]

        theme_light : typing.Optional[str]

        theme_light_overrides : typing.Optional[typing.Any]

        theme_dark_overrides : typing.Optional[typing.Any]

        text_direction : typing.Optional[str]

        policies : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUserResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.create_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(
            meta=meta,
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
            location=location,
            title=title,
            description=description,
            tags=tags,
            avatar=avatar,
            language=language,
            tfa_secret=tfa_secret,
            status=status,
            role=role,
            token=token,
            last_access=last_access,
            last_page=last_page,
            provider=provider,
            external_identifier=external_identifier,
            auth_data=auth_data,
            email_notifications=email_notifications,
            appearance=appearance,
            theme_dark=theme_dark,
            theme_light=theme_light,
            theme_light_overrides=theme_light_overrides,
            theme_dark_overrides=theme_dark_overrides,
            text_direction=text_direction,
            policies=policies,
            request_options=request_options,
        )
        return _response.data

    async def delete_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing users.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.delete_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_users(request_options=request_options)
        return _response.data

    async def update_users(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Users] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateUsersResponse:
        """
        Update multiple users at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        data : typing.Optional[Users]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateUsersResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.update_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_users(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    async def get_user(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUserResponse:
        """
        Retrieve a single user by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.get_user(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def delete_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing user

        Parameters
        ----------
        id : str
            Unique identifier for the object.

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.delete_user(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(id, request_options=request_options)
        return _response.data

    async def update_user(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        avatar: typing.Optional[UsersAvatar] = OMIT,
        language: typing.Optional[str] = OMIT,
        tfa_secret: typing.Optional[str] = OMIT,
        status: typing.Optional[UsersStatus] = OMIT,
        role: typing.Optional[UsersRole] = OMIT,
        token: typing.Optional[str] = OMIT,
        last_access: typing.Optional[dt.datetime] = OMIT,
        last_page: typing.Optional[str] = OMIT,
        provider: typing.Optional[str] = OMIT,
        external_identifier: typing.Optional[str] = OMIT,
        auth_data: typing.Optional[typing.Any] = OMIT,
        email_notifications: typing.Optional[bool] = OMIT,
        appearance: typing.Optional[str] = OMIT,
        theme_dark: typing.Optional[str] = OMIT,
        theme_light: typing.Optional[str] = OMIT,
        theme_light_overrides: typing.Optional[typing.Any] = OMIT,
        theme_dark_overrides: typing.Optional[typing.Any] = OMIT,
        text_direction: typing.Optional[str] = OMIT,
        policies: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateUserResponse:
        """
        Update an existing user

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the user.

        first_name : typing.Optional[str]
            First name of the user.

        last_name : typing.Optional[str]
            Last name of the user.

        email : typing.Optional[str]
            Unique email address for the user.

        password : typing.Optional[str]
            Password of the user.

        location : typing.Optional[str]
            The user's location.

        title : typing.Optional[str]
            The user's title.

        description : typing.Optional[str]
            The user's description.

        tags : typing.Optional[typing.Sequence[str]]
            The user's tags.

        avatar : typing.Optional[UsersAvatar]
            The user's avatar.

        language : typing.Optional[str]
            The user's language used in Directus.

        tfa_secret : typing.Optional[str]
            The 2FA secret string that's used to generate one time passwords.

        status : typing.Optional[UsersStatus]
            Status of the user.

        role : typing.Optional[UsersRole]
            Unique identifier of the role of this user.

        token : typing.Optional[str]
            Static token for the user.

        last_access : typing.Optional[dt.datetime]
            When this user used the API last.

        last_page : typing.Optional[str]
            Last page that the user was on.

        provider : typing.Optional[str]

        external_identifier : typing.Optional[str]

        auth_data : typing.Optional[typing.Any]

        email_notifications : typing.Optional[bool]

        appearance : typing.Optional[str]

        theme_dark : typing.Optional[str]

        theme_light : typing.Optional[str]

        theme_light_overrides : typing.Optional[typing.Any]

        theme_dark_overrides : typing.Optional[typing.Any]

        text_direction : typing.Optional[str]

        policies : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateUserResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.update_user(
                id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
            location=location,
            title=title,
            description=description,
            tags=tags,
            avatar=avatar,
            language=language,
            tfa_secret=tfa_secret,
            status=status,
            role=role,
            token=token,
            last_access=last_access,
            last_page=last_page,
            provider=provider,
            external_identifier=external_identifier,
            auth_data=auth_data,
            email_notifications=email_notifications,
            appearance=appearance,
            theme_dark=theme_dark,
            theme_light=theme_light,
            theme_light_overrides=theme_light_overrides,
            theme_dark_overrides=theme_dark_overrides,
            text_direction=text_direction,
            policies=policies,
            request_options=request_options,
        )
        return _response.data

    async def invite(
        self, *, email: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteResponse:
        """
        Invites one or more users to this project. It creates a user with an invited status, and then sends an email to the user with instructions on how to activate their account.

        Parameters
        ----------
        email : typing.Optional[str]
            Email address or array of email addresses of the to-be-invited user(s).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.invite()


        asyncio.run(main())
        """
        _response = await self._raw_client.invite(email=email, request_options=request_options)
        return _response.data

    async def accept_invite(
        self,
        *,
        token: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AcceptInviteResponse:
        """
        Accepts and enables an invited user using a JWT invitation token.

        Parameters
        ----------
        token : typing.Optional[str]
            Accept invite token.

        password : typing.Optional[str]
            Password of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AcceptInviteResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.accept_invite()


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_invite(
            token=token, password=password, request_options=request_options
        )
        return _response.data

    async def get_me(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMeResponse:
        """
        Retrieve the currently authenticated user.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMeResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.get_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_me(fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def update_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UpdateMeResponse:
        """
        Update the currently authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateMeResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.update_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_me(request_options=request_options)
        return _response.data

    async def update_last_used_page_me(
        self, *, last_page: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates the last used page field of the currently authenticated user. This is used internally to be able to open the Directus admin app from the last page you used.

        Parameters
        ----------
        last_page : typing.Optional[str]
            Path of the page you used last.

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.update_last_used_page_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_last_used_page_me(
            last_page=last_page, request_options=request_options
        )
        return _response.data

    async def me_tfa_enable(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Enables two-factor authentication for the currently authenticated user.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.me_tfa_enable()


        asyncio.run(main())
        """
        _response = await self._raw_client.me_tfa_enable(request_options=request_options)
        return _response.data

    async def me_tfa_disable(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Disables two-factor authentication for the currently authenticated user.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.me_tfa_disable()


        asyncio.run(main())
        """
        _response = await self._raw_client.me_tfa_disable(request_options=request_options)
        return _response.data
