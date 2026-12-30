

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.identity_service_v1bind_email_request import IdentityServiceV1BindEmailRequest
from ..types.identity_service_v1bind_phone_request import IdentityServiceV1BindPhoneRequest
from ..types.identity_service_v1email_verification import IdentityServiceV1EmailVerification
from ..types.identity_service_v1phone_verification import IdentityServiceV1PhoneVerification
from ..types.identity_service_v1user import IdentityServiceV1User
from .raw_client import AsyncRawUserprofileserviceClient, RawUserprofileserviceClient


OMIT = typing.cast(typing.Any, ...)


class UserprofileserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserprofileserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserprofileserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserprofileserviceClient
        """
        return self._raw_client

    def getuser(self, *, request_options: typing.Optional[RequestOptions] = None) -> IdentityServiceV1User:
        """
        获取用户资料

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityServiceV1User
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userprofileservice.getuser()
        """
        _response = self._raw_client.getuser(request_options=request_options)
        return _response.data

    def updateuser(
        self,
        *,
        data: IdentityServiceV1User,
        id: typing.Optional[int] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        更新用户资料

        Parameters
        ----------
        data : IdentityServiceV1User

        id : typing.Optional[int]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, IdentityServiceV1User

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userprofileservice.updateuser(
            data=IdentityServiceV1User(),
        )
        """
        _response = self._raw_client.updateuser(
            data=data, id=id, update_mask=update_mask, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    def bindcontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1BindPhoneRequest] = OMIT,
        email: typing.Optional[IdentityServiceV1BindEmailRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        绑定手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1BindPhoneRequest]

        email : typing.Optional[IdentityServiceV1BindEmailRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userprofileservice.bindcontact()
        """
        _response = self._raw_client.bindcontact(phone=phone, email=email, request_options=request_options)
        return _response.data

    def verifycontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1PhoneVerification] = OMIT,
        email: typing.Optional[IdentityServiceV1EmailVerification] = OMIT,
        verification_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        验证手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1PhoneVerification]

        email : typing.Optional[IdentityServiceV1EmailVerification]

        verification_id : typing.Optional[str]
            服务端生成的验证码会话ID（可选）

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userprofileservice.verifycontact()
        """
        _response = self._raw_client.verifycontact(
            phone=phone, email=email, verification_id=verification_id, request_options=request_options
        )
        return _response.data

    def changepassword(
        self,
        *,
        old_password: typing.Optional[str] = OMIT,
        new_password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        修改用户密码

        Parameters
        ----------
        old_password : typing.Optional[str]
            旧密码

        new_password : typing.Optional[str]
            新密码

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userprofileservice.changepassword()
        """
        _response = self._raw_client.changepassword(
            old_password=old_password, new_password=new_password, request_options=request_options
        )
        return _response.data


class AsyncUserprofileserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserprofileserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserprofileserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserprofileserviceClient
        """
        return self._raw_client

    async def getuser(self, *, request_options: typing.Optional[RequestOptions] = None) -> IdentityServiceV1User:
        """
        获取用户资料

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityServiceV1User
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userprofileservice.getuser()


        asyncio.run(main())
        """
        _response = await self._raw_client.getuser(request_options=request_options)
        return _response.data

    async def updateuser(
        self,
        *,
        data: IdentityServiceV1User,
        id: typing.Optional[int] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        更新用户资料

        Parameters
        ----------
        data : IdentityServiceV1User

        id : typing.Optional[int]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IdentityServiceV1User

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userprofileservice.updateuser(
                data=IdentityServiceV1User(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updateuser(
            data=data, id=id, update_mask=update_mask, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    async def bindcontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1BindPhoneRequest] = OMIT,
        email: typing.Optional[IdentityServiceV1BindEmailRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        绑定手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1BindPhoneRequest]

        email : typing.Optional[IdentityServiceV1BindEmailRequest]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userprofileservice.bindcontact()


        asyncio.run(main())
        """
        _response = await self._raw_client.bindcontact(phone=phone, email=email, request_options=request_options)
        return _response.data

    async def verifycontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1PhoneVerification] = OMIT,
        email: typing.Optional[IdentityServiceV1EmailVerification] = OMIT,
        verification_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        验证手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1PhoneVerification]

        email : typing.Optional[IdentityServiceV1EmailVerification]

        verification_id : typing.Optional[str]
            服务端生成的验证码会话ID（可选）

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userprofileservice.verifycontact()


        asyncio.run(main())
        """
        _response = await self._raw_client.verifycontact(
            phone=phone, email=email, verification_id=verification_id, request_options=request_options
        )
        return _response.data

    async def changepassword(
        self,
        *,
        old_password: typing.Optional[str] = OMIT,
        new_password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        修改用户密码

        Parameters
        ----------
        old_password : typing.Optional[str]
            旧密码

        new_password : typing.Optional[str]
            新密码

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userprofileservice.changepassword()


        asyncio.run(main())
        """
        _response = await self._raw_client.changepassword(
            old_password=old_password, new_password=new_password, request_options=request_options
        )
        return _response.data
