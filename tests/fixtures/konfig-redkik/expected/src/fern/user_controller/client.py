

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.generate_secret_response import GenerateSecretResponse
from ..types.organization import Organization
from ..types.role_mapping import RoleMapping
from ..types.role_response import RoleResponse
from ..types.user import User
from ..types.user_dto import UserDto
from ..types.user_form_dto import UserFormDto
from ..types.user_profile_update import UserProfileUpdate
from ..types.user_profile_update_mfa_type import UserProfileUpdateMfaType
from ..types.where_filter import WhereFilter
from .raw_client import AsyncRawUserControllerClient, RawUserControllerClient
from .types.users_fetch_response import UsersFetchResponse


OMIT = typing.cast(typing.Any, ...)


class UserControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserControllerClient
        """
        return self._raw_client

    def users_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsersFetchResponse:
        """
        Fetches users in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersFetchResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_fetch()
        """
        _response = self._raw_client.users_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def users_create(
        self,
        *,
        name: str,
        email: str,
        roles: typing.Sequence[typing.Any],
        date_format: str,
        timezone: str,
        locale: str,
        id: typing.Optional[str] = OMIT,
        organization: typing.Optional[Organization] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        profile: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserDto:
        """
        Parameters
        ----------
        name : str

        email : str

        roles : typing.Sequence[typing.Any]

        date_format : str

        timezone : str

        locale : str

        id : typing.Optional[str]

        organization : typing.Optional[Organization]

        organization_id : typing.Optional[str]

        profile : typing.Optional[typing.Dict[str, typing.Any]]

        created_at : typing.Optional[str]

        deleted_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_create(
            name="name",
            email="email",
            roles=[],
            date_format="dateFormat",
            timezone="timezone",
            locale="locale",
        )
        """
        _response = self._raw_client.users_create(
            name=name,
            email=email,
            roles=roles,
            date_format=date_format,
            timezone=timezone,
            locale=locale,
            id=id,
            organization=organization,
            organization_id=organization_id,
            profile=profile,
            created_at=created_at,
            deleted_at=deleted_at,
            request_options=request_options,
        )
        return _response.data

    def users_fetch_all(
        self,
        *,
        skip: typing.Optional[float] = None,
        take: typing.Optional[float] = None,
        relations: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserDto]:
        """
        Parameters
        ----------
        skip : typing.Optional[float]

        take : typing.Optional[float]

        relations : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        order : typing.Optional[typing.Dict[str, typing.Any]]

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserDto]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_fetch_all()
        """
        _response = self._raw_client.users_fetch_all(
            skip=skip,
            take=take,
            relations=relations,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def users_generate_otp_secret(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenerateSecretResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenerateSecretResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_generate_otp_secret()
        """
        _response = self._raw_client.users_generate_otp_secret(request_options=request_options)
        return _response.data

    def users_get_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> UserFormDto:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserFormDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_get_by_id(
            id="id",
        )
        """
        _response = self._raw_client.users_get_by_id(id, request_options=request_options)
        return _response.data

    def users_soft_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_soft_delete(
            id="id",
        )
        """
        _response = self._raw_client.users_soft_delete(id, request_options=request_options)
        return _response.data

    def users_update(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[RoleMapping]] = OMIT,
        organization: typing.Optional[Organization] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        profile: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        date_format: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        locale: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserDto:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        email : typing.Optional[str]

        roles : typing.Optional[typing.Sequence[RoleMapping]]

        organization : typing.Optional[Organization]

        organization_id : typing.Optional[str]

        profile : typing.Optional[typing.Dict[str, typing.Any]]

        date_format : typing.Optional[str]

        timezone : typing.Optional[str]

        locale : typing.Optional[str]

        created_at : typing.Optional[str]

        deleted_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_update(
            id_path_param="id",
        )
        """
        _response = self._raw_client.users_update(
            id_path_param,
            id=id,
            name=name,
            email=email,
            roles=roles,
            organization=organization,
            organization_id=organization_id,
            profile=profile,
            date_format=date_format,
            timezone=timezone,
            locale=locale,
            created_at=created_at,
            deleted_at=deleted_at,
            request_options=request_options,
        )
        return _response.data

    def users_profile(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_profile(
            id="id",
        )
        """
        _response = self._raw_client.users_profile(id, request_options=request_options)
        return _response.data

    def users_update_profile(
        self,
        id_: str,
        *,
        name: str,
        email: str,
        date_format: str,
        timezone: str,
        id: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        old_password: typing.Optional[str] = OMIT,
        mfa_type: typing.Optional[UserProfileUpdateMfaType] = OMIT,
        phone: typing.Optional[str] = OMIT,
        mfa_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserProfileUpdate:
        """
        Parameters
        ----------
        id_ : str

        name : str

        email : str

        date_format : str

        timezone : str

        id : typing.Optional[str]

        password : typing.Optional[str]

        old_password : typing.Optional[str]

        mfa_type : typing.Optional[UserProfileUpdateMfaType]

        phone : typing.Optional[str]

        mfa_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfileUpdate
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_update_profile(
            id_="id",
            name="name",
            email="email",
            date_format="dateFormat",
            timezone="timezone",
        )
        """
        _response = self._raw_client.users_update_profile(
            id_,
            name=name,
            email=email,
            date_format=date_format,
            timezone=timezone,
            id=id,
            password=password,
            old_password=old_password,
            mfa_type=mfa_type,
            phone=phone,
            mfa_code=mfa_code,
            request_options=request_options,
        )
        return _response.data

    def users_setup_otp(
        self, *, mfa_secret: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> UserProfileUpdate:
        """
        Parameters
        ----------
        mfa_secret : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfileUpdate
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_setup_otp()
        """
        _response = self._raw_client.users_setup_otp(mfa_secret=mfa_secret, request_options=request_options)
        return _response.data

    def users_get_roles(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RoleResponse]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RoleResponse]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_get_roles(
            id="id",
        )
        """
        _response = self._raw_client.users_get_roles(id, request_options=request_options)
        return _response.data

    def users_change_password(
        self,
        *,
        oldpassword: typing.Optional[str] = OMIT,
        newpassword: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Parameters
        ----------
        oldpassword : typing.Optional[str]

        newpassword : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_change_password()
        """
        _response = self._raw_client.users_change_password(
            oldpassword=oldpassword, newpassword=newpassword, request_options=request_options
        )
        return _response.data

    def users_reset_password(
        self, *, password: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_reset_password()
        """
        _response = self._raw_client.users_reset_password(password=password, request_options=request_options)
        return _response.data

    def users_reset_password_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_reset_password_by_id(
            id="id",
        )
        """
        _response = self._raw_client.users_reset_password_by_id(id, request_options=request_options)
        return _response.data

    def users_generate_mfa_code(
        self, *, user_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_generate_mfa_code()
        """
        _response = self._raw_client.users_generate_mfa_code(user_id=user_id, request_options=request_options)
        return _response.data

    def users_reset_mfa_type(
        self, *, mfa_code: str, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Parameters
        ----------
        mfa_code : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_controller.users_reset_mfa_type(
            mfa_code="mfaCode",
            user_id="userId",
        )
        """
        _response = self._raw_client.users_reset_mfa_type(
            mfa_code=mfa_code, user_id=user_id, request_options=request_options
        )
        return _response.data


class AsyncUserControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserControllerClient
        """
        return self._raw_client

    async def users_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsersFetchResponse:
        """
        Fetches users in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersFetchResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_fetch()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def users_create(
        self,
        *,
        name: str,
        email: str,
        roles: typing.Sequence[typing.Any],
        date_format: str,
        timezone: str,
        locale: str,
        id: typing.Optional[str] = OMIT,
        organization: typing.Optional[Organization] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        profile: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserDto:
        """
        Parameters
        ----------
        name : str

        email : str

        roles : typing.Sequence[typing.Any]

        date_format : str

        timezone : str

        locale : str

        id : typing.Optional[str]

        organization : typing.Optional[Organization]

        organization_id : typing.Optional[str]

        profile : typing.Optional[typing.Dict[str, typing.Any]]

        created_at : typing.Optional[str]

        deleted_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_create(
                name="name",
                email="email",
                roles=[],
                date_format="dateFormat",
                timezone="timezone",
                locale="locale",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_create(
            name=name,
            email=email,
            roles=roles,
            date_format=date_format,
            timezone=timezone,
            locale=locale,
            id=id,
            organization=organization,
            organization_id=organization_id,
            profile=profile,
            created_at=created_at,
            deleted_at=deleted_at,
            request_options=request_options,
        )
        return _response.data

    async def users_fetch_all(
        self,
        *,
        skip: typing.Optional[float] = None,
        take: typing.Optional[float] = None,
        relations: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserDto]:
        """
        Parameters
        ----------
        skip : typing.Optional[float]

        take : typing.Optional[float]

        relations : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        order : typing.Optional[typing.Dict[str, typing.Any]]

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_fetch_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_fetch_all(
            skip=skip,
            take=take,
            relations=relations,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def users_generate_otp_secret(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenerateSecretResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenerateSecretResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_generate_otp_secret()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_generate_otp_secret(request_options=request_options)
        return _response.data

    async def users_get_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> UserFormDto:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserFormDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_get_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_get_by_id(id, request_options=request_options)
        return _response.data

    async def users_soft_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_soft_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_soft_delete(id, request_options=request_options)
        return _response.data

    async def users_update(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[RoleMapping]] = OMIT,
        organization: typing.Optional[Organization] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        profile: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        date_format: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        locale: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserDto:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        email : typing.Optional[str]

        roles : typing.Optional[typing.Sequence[RoleMapping]]

        organization : typing.Optional[Organization]

        organization_id : typing.Optional[str]

        profile : typing.Optional[typing.Dict[str, typing.Any]]

        date_format : typing.Optional[str]

        timezone : typing.Optional[str]

        locale : typing.Optional[str]

        created_at : typing.Optional[str]

        deleted_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_update(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_update(
            id_path_param,
            id=id,
            name=name,
            email=email,
            roles=roles,
            organization=organization,
            organization_id=organization_id,
            profile=profile,
            date_format=date_format,
            timezone=timezone,
            locale=locale,
            created_at=created_at,
            deleted_at=deleted_at,
            request_options=request_options,
        )
        return _response.data

    async def users_profile(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_profile(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_profile(id, request_options=request_options)
        return _response.data

    async def users_update_profile(
        self,
        id_: str,
        *,
        name: str,
        email: str,
        date_format: str,
        timezone: str,
        id: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        old_password: typing.Optional[str] = OMIT,
        mfa_type: typing.Optional[UserProfileUpdateMfaType] = OMIT,
        phone: typing.Optional[str] = OMIT,
        mfa_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserProfileUpdate:
        """
        Parameters
        ----------
        id_ : str

        name : str

        email : str

        date_format : str

        timezone : str

        id : typing.Optional[str]

        password : typing.Optional[str]

        old_password : typing.Optional[str]

        mfa_type : typing.Optional[UserProfileUpdateMfaType]

        phone : typing.Optional[str]

        mfa_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfileUpdate
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_update_profile(
                id_="id",
                name="name",
                email="email",
                date_format="dateFormat",
                timezone="timezone",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_update_profile(
            id_,
            name=name,
            email=email,
            date_format=date_format,
            timezone=timezone,
            id=id,
            password=password,
            old_password=old_password,
            mfa_type=mfa_type,
            phone=phone,
            mfa_code=mfa_code,
            request_options=request_options,
        )
        return _response.data

    async def users_setup_otp(
        self, *, mfa_secret: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> UserProfileUpdate:
        """
        Parameters
        ----------
        mfa_secret : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfileUpdate
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_setup_otp()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_setup_otp(mfa_secret=mfa_secret, request_options=request_options)
        return _response.data

    async def users_get_roles(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RoleResponse]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RoleResponse]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_get_roles(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_get_roles(id, request_options=request_options)
        return _response.data

    async def users_change_password(
        self,
        *,
        oldpassword: typing.Optional[str] = OMIT,
        newpassword: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Parameters
        ----------
        oldpassword : typing.Optional[str]

        newpassword : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_change_password()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_change_password(
            oldpassword=oldpassword, newpassword=newpassword, request_options=request_options
        )
        return _response.data

    async def users_reset_password(
        self, *, password: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_reset_password()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_reset_password(password=password, request_options=request_options)
        return _response.data

    async def users_reset_password_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_reset_password_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_reset_password_by_id(id, request_options=request_options)
        return _response.data

    async def users_generate_mfa_code(
        self, *, user_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_generate_mfa_code()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_generate_mfa_code(user_id=user_id, request_options=request_options)
        return _response.data

    async def users_reset_mfa_type(
        self, *, mfa_code: str, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Parameters
        ----------
        mfa_code : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_controller.users_reset_mfa_type(
                mfa_code="mfaCode",
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_reset_mfa_type(
            mfa_code=mfa_code, user_id=user_id, request_options=request_options
        )
        return _response.data
