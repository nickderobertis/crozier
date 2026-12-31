

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base64data import Base64Data
from ..types.checker_status import CheckerStatus
from ..types.credential_sharing import CredentialSharing
from ..types.uid import Uid
from ..types.user_role_credential import UserRoleCredential
from .raw_client import AsyncRawCredentialsClient, RawCredentialsClient


OMIT = typing.cast(typing.Any, ...)


class CredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCredentialsClient
        """
        return self._raw_client

    def patch_user_role_credential(
        self,
        credential_uid: Uid,
        *,
        credential_data: typing.Optional[Base64Data] = OMIT,
        status: typing.Optional[CheckerStatus] = OMIT,
        last_checked_at: typing.Optional[dt.datetime] = OMIT,
        sharing: typing.Optional[CredentialSharing] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRoleCredential:
        """
        Patch the properties of a user-role credential. Returns 409 Conflict if the credentials do not match the structure of previously created credentials.

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        credential_data : typing.Optional[Base64Data]

        status : typing.Optional[CheckerStatus]

        last_checked_at : typing.Optional[dt.datetime]
            The last date time the credential was checked.

        sharing : typing.Optional[CredentialSharing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoleCredential
            Identifying information about a credential.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.credentials.patch_user_role_credential(
            credential_uid="credentialUid",
        )
        """
        _response = self._raw_client.patch_user_role_credential(
            credential_uid,
            credential_data=credential_data,
            status=status,
            last_checked_at=last_checked_at,
            sharing=sharing,
            request_options=request_options,
        )
        return _response.data

    def put_user_role_credential_user(
        self, credential_uid: Uid, user_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Assign a user to a user-role credential. Credentials with sharing of "one" will return a 409 status code when a request is received to add further users. Credentials with sharing of "all" will return a 409 status code on any request to add users. There is not limit to the number of users that may be added for sharing of "many".

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        user_uid : str
            Unique identifier for a user.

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
        )
        client.credentials.put_user_role_credential_user(
            credential_uid="credentialUid",
            user_uid="userUid",
        )
        """
        _response = self._raw_client.put_user_role_credential_user(
            credential_uid, user_uid, request_options=request_options
        )
        return _response.data

    def delete_user_role_credential_user(
        self, credential_uid: Uid, user_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a user from a user-role credential.

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        user_uid : str
            Unique identifier for a user.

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
        )
        client.credentials.delete_user_role_credential_user(
            credential_uid="credentialUid",
            user_uid="userUid",
        )
        """
        _response = self._raw_client.delete_user_role_credential_user(
            credential_uid, user_uid, request_options=request_options
        )
        return _response.data


class AsyncCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCredentialsClient
        """
        return self._raw_client

    async def patch_user_role_credential(
        self,
        credential_uid: Uid,
        *,
        credential_data: typing.Optional[Base64Data] = OMIT,
        status: typing.Optional[CheckerStatus] = OMIT,
        last_checked_at: typing.Optional[dt.datetime] = OMIT,
        sharing: typing.Optional[CredentialSharing] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRoleCredential:
        """
        Patch the properties of a user-role credential. Returns 409 Conflict if the credentials do not match the structure of previously created credentials.

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        credential_data : typing.Optional[Base64Data]

        status : typing.Optional[CheckerStatus]

        last_checked_at : typing.Optional[dt.datetime]
            The last date time the credential was checked.

        sharing : typing.Optional[CredentialSharing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoleCredential
            Identifying information about a credential.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.credentials.patch_user_role_credential(
                credential_uid="credentialUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_user_role_credential(
            credential_uid,
            credential_data=credential_data,
            status=status,
            last_checked_at=last_checked_at,
            sharing=sharing,
            request_options=request_options,
        )
        return _response.data

    async def put_user_role_credential_user(
        self, credential_uid: Uid, user_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Assign a user to a user-role credential. Credentials with sharing of "one" will return a 409 status code when a request is received to add further users. Credentials with sharing of "all" will return a 409 status code on any request to add users. There is not limit to the number of users that may be added for sharing of "many".

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        user_uid : str
            Unique identifier for a user.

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
        )


        async def main() -> None:
            await client.credentials.put_user_role_credential_user(
                credential_uid="credentialUid",
                user_uid="userUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_user_role_credential_user(
            credential_uid, user_uid, request_options=request_options
        )
        return _response.data

    async def delete_user_role_credential_user(
        self, credential_uid: Uid, user_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a user from a user-role credential.

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        user_uid : str
            Unique identifier for a user.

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
        )


        async def main() -> None:
            await client.credentials.delete_user_role_credential_user(
                credential_uid="credentialUid",
                user_uid="userUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_role_credential_user(
            credential_uid, user_uid, request_options=request_options
        )
        return _response.data
