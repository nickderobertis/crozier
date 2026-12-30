

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.human_access_response import HumanAccessResponse
from ..types.local_password_reset_response import LocalPasswordResetResponse
from ..types.permission_grant_list_response import PermissionGrantListResponse
from ..types.principal_create_response import PrincipalCreateResponse
from ..types.principal_group_list_response import PrincipalGroupListResponse
from ..types.principal_list_response import PrincipalListResponse
from ..types.principal_response import PrincipalResponse
from ..types.work_review_response import WorkReviewResponse
from .raw_client import AsyncRawPrincipalsClient, RawPrincipalsClient
from .types.work_classify_request_authorization_kind import WorkClassifyRequestAuthorizationKind


OMIT = typing.cast(typing.Any, ...)


class PrincipalsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPrincipalsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPrincipalsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPrincipalsClient
        """
        return self._raw_client

    def ankole_web_principal_controller_groups(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupListResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupListResponse
            Principal groups

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_groups(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_principal_controller_groups(uid, request_options=request_options)
        return _response.data

    def ankole_web_principal_controller_create_local_password_reset(
        self,
        uid: str,
        *,
        must_change_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalPasswordResetResponse:
        """
        Parameters
        ----------
        uid : str


        must_change_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalPasswordResetResponse
            New one-time password

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_create_local_password_reset(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_principal_controller_create_local_password_reset(
            uid, must_change_password=must_change_password, request_options=request_options
        )
        return _response.data

    def ankole_web_human_access_controller_retry_cleanup(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_retry_cleanup(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_human_access_controller_retry_cleanup(
            uid, request_options=request_options
        )
        return _response.data

    def ankole_web_principal_controller_grants(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantListResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantListResponse
            Permission grants

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_grants(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_principal_controller_grants(uid, request_options=request_options)
        return _response.data

    def ankole_web_human_access_controller_unresolved_work(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkReviewResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkReviewResponse
            Work review

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_unresolved_work()
        """
        _response = self._raw_client.ankole_web_human_access_controller_unresolved_work(request_options=request_options)
        return _response.data

    def ankole_web_human_access_controller_classify_work(
        self,
        *,
        authorization_kind: WorkClassifyRequestAuthorizationKind,
        id: str,
        kind: str,
        reason: str,
        human_uid: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkReviewResponse:
        """
        Parameters
        ----------
        authorization_kind : WorkClassifyRequestAuthorizationKind

        id : str

        kind : str

        reason : str

        human_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkReviewResponse
            Work review

        Examples
        --------
        from fern.principals import WorkClassifyRequestAuthorizationKind

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_classify_work(
            authorization_kind=WorkClassifyRequestAuthorizationKind.HUMAN,
            id="id",
            kind="kind",
            reason="reason",
        )
        """
        _response = self._raw_client.ankole_web_human_access_controller_classify_work(
            authorization_kind=authorization_kind,
            id=id,
            kind=kind,
            reason=reason,
            human_uid=human_uid,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_principal_controller_index(
        self, *, include_disabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalListResponse:
        """
        Parameters
        ----------
        include_disabled : typing.Optional[bool]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalListResponse
            Principals

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_index()
        """
        _response = self._raw_client.ankole_web_principal_controller_index(
            include_disabled=include_disabled, request_options=request_options
        )
        return _response.data

    def ankole_web_principal_controller_create(
        self,
        *,
        email: str,
        display_name: typing.Optional[str] = OMIT,
        must_change_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalCreateResponse:
        """
        Parameters
        ----------
        email : str

        display_name : typing.Optional[str]

        must_change_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalCreateResponse
            Created user

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_create(
            email="email",
        )
        """
        _response = self._raw_client.ankole_web_principal_controller_create(
            email=email,
            display_name=display_name,
            must_change_password=must_change_password,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_human_access_controller_clear_restriction(
        self,
        uid: str,
        restriction_id: str,
        *,
        operation_id: str,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        restriction_id : str


        operation_id : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_clear_restriction(
            uid="uid",
            restriction_id="restriction_id",
            operation_id="operation_id",
            reason="reason",
        )
        """
        _response = self._raw_client.ankole_web_human_access_controller_clear_restriction(
            uid, restriction_id, operation_id=operation_id, reason=reason, request_options=request_options
        )
        return _response.data

    def ankole_web_human_access_controller_show(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_show(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_human_access_controller_show(uid, request_options=request_options)
        return _response.data

    def ankole_web_principal_controller_show(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalResponse
            Principal

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_show(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_principal_controller_show(uid, request_options=request_options)
        return _response.data

    def ankole_web_principal_controller_update(
        self,
        uid: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalResponse:
        """
        Parameters
        ----------
        uid : str


        display_name : typing.Optional[str]

        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalResponse
            Principal

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_principal_controller_update(
            uid="uid",
        )
        """
        _response = self._raw_client.ankole_web_principal_controller_update(
            uid, display_name=display_name, email=email, request_options=request_options
        )
        return _response.data

    def ankole_web_human_access_controller_disable(
        self, uid: str, *, operation_id: str, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        operation_id : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_disable(
            uid="uid",
            operation_id="operation_id",
            reason="reason",
        )
        """
        _response = self._raw_client.ankole_web_human_access_controller_disable(
            uid, operation_id=operation_id, reason=reason, request_options=request_options
        )
        return _response.data

    def ankole_web_human_access_controller_restore(
        self,
        uid: str,
        *,
        identity_verified: bool,
        operation_id: str,
        reason: str,
        review_fingerprint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        identity_verified : bool

        operation_id : str

        reason : str

        review_fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.principals.ankole_web_human_access_controller_restore(
            uid="uid",
            identity_verified=True,
            operation_id="operation_id",
            reason="reason",
            review_fingerprint="review_fingerprint",
        )
        """
        _response = self._raw_client.ankole_web_human_access_controller_restore(
            uid,
            identity_verified=identity_verified,
            operation_id=operation_id,
            reason=reason,
            review_fingerprint=review_fingerprint,
            request_options=request_options,
        )
        return _response.data


class AsyncPrincipalsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPrincipalsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPrincipalsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPrincipalsClient
        """
        return self._raw_client

    async def ankole_web_principal_controller_groups(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupListResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupListResponse
            Principal groups

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_groups(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_groups(uid, request_options=request_options)
        return _response.data

    async def ankole_web_principal_controller_create_local_password_reset(
        self,
        uid: str,
        *,
        must_change_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalPasswordResetResponse:
        """
        Parameters
        ----------
        uid : str


        must_change_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalPasswordResetResponse
            New one-time password

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_create_local_password_reset(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_create_local_password_reset(
            uid, must_change_password=must_change_password, request_options=request_options
        )
        return _response.data

    async def ankole_web_human_access_controller_retry_cleanup(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_retry_cleanup(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_retry_cleanup(
            uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_principal_controller_grants(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantListResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantListResponse
            Permission grants

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_grants(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_grants(uid, request_options=request_options)
        return _response.data

    async def ankole_web_human_access_controller_unresolved_work(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkReviewResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkReviewResponse
            Work review

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_unresolved_work()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_unresolved_work(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_human_access_controller_classify_work(
        self,
        *,
        authorization_kind: WorkClassifyRequestAuthorizationKind,
        id: str,
        kind: str,
        reason: str,
        human_uid: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkReviewResponse:
        """
        Parameters
        ----------
        authorization_kind : WorkClassifyRequestAuthorizationKind

        id : str

        kind : str

        reason : str

        human_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkReviewResponse
            Work review

        Examples
        --------
        import asyncio

        from fern.principals import WorkClassifyRequestAuthorizationKind

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_classify_work(
                authorization_kind=WorkClassifyRequestAuthorizationKind.HUMAN,
                id="id",
                kind="kind",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_classify_work(
            authorization_kind=authorization_kind,
            id=id,
            kind=kind,
            reason=reason,
            human_uid=human_uid,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_principal_controller_index(
        self, *, include_disabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalListResponse:
        """
        Parameters
        ----------
        include_disabled : typing.Optional[bool]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalListResponse
            Principals

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_index(
            include_disabled=include_disabled, request_options=request_options
        )
        return _response.data

    async def ankole_web_principal_controller_create(
        self,
        *,
        email: str,
        display_name: typing.Optional[str] = OMIT,
        must_change_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalCreateResponse:
        """
        Parameters
        ----------
        email : str

        display_name : typing.Optional[str]

        must_change_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalCreateResponse
            Created user

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_create(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_create(
            email=email,
            display_name=display_name,
            must_change_password=must_change_password,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_human_access_controller_clear_restriction(
        self,
        uid: str,
        restriction_id: str,
        *,
        operation_id: str,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        restriction_id : str


        operation_id : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_clear_restriction(
                uid="uid",
                restriction_id="restriction_id",
                operation_id="operation_id",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_clear_restriction(
            uid, restriction_id, operation_id=operation_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def ankole_web_human_access_controller_show(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_show(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_show(uid, request_options=request_options)
        return _response.data

    async def ankole_web_principal_controller_show(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalResponse:
        """
        Parameters
        ----------
        uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalResponse
            Principal

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_show(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_show(uid, request_options=request_options)
        return _response.data

    async def ankole_web_principal_controller_update(
        self,
        uid: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalResponse:
        """
        Parameters
        ----------
        uid : str


        display_name : typing.Optional[str]

        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalResponse
            Principal

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_principal_controller_update(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_principal_controller_update(
            uid, display_name=display_name, email=email, request_options=request_options
        )
        return _response.data

    async def ankole_web_human_access_controller_disable(
        self, uid: str, *, operation_id: str, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        operation_id : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_disable(
                uid="uid",
                operation_id="operation_id",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_disable(
            uid, operation_id=operation_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def ankole_web_human_access_controller_restore(
        self,
        uid: str,
        *,
        identity_verified: bool,
        operation_id: str,
        reason: str,
        review_fingerprint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HumanAccessResponse:
        """
        Parameters
        ----------
        uid : str


        identity_verified : bool

        operation_id : str

        reason : str

        review_fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HumanAccessResponse
            Human access

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.principals.ankole_web_human_access_controller_restore(
                uid="uid",
                identity_verified=True,
                operation_id="operation_id",
                reason="reason",
                review_fingerprint="review_fingerprint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_human_access_controller_restore(
            uid,
            identity_verified=identity_verified,
            operation_id=operation_id,
            reason=reason,
            review_fingerprint=review_fingerprint,
            request_options=request_options,
        )
        return _response.data
