

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.o_auth_application import OAuthApplication
from ..types.o_auth_application_with_secret import OAuthApplicationWithSecret
from ..types.o_auth_applications import OAuthApplications
from .raw_client import AsyncRawOAuthApplicationsClient, RawOAuthApplicationsClient


OMIT = typing.cast(typing.Any, ...)


class OAuthApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOAuthApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOAuthApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOAuthApplicationsClient
        """
        return self._raw_client

    def o_auth_applications_list_sorted_by_descending_creation_date(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApplications:
        """
        This request returns the list of OAuth applications for an instance.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The OAuth applications are ordered by descending creation date.
        Most recent OAuth applications will be returned first.

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplications
            A list of OAuth applications

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_applications.o_auth_applications_list_sorted_by_descending_creation_date()
        """
        _response = self._raw_client.o_auth_applications_list_sorted_by_descending_creation_date(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def o_auth_applications_create_new_application(
        self,
        *,
        name: str,
        callback_url: str,
        scopes: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApplicationWithSecret:
        """
        Creates a new OAuth application with the given name and callback URL for an instance.
        The callback URL must be a valid url.
        All URL schemes are allowed such as `http://`, `https://`, `myapp://`, etc...

        Parameters
        ----------
        name : str
            The name of the new OAuth application

        callback_url : str
            The callback URL of the new OAuth application

        scopes : typing.Optional[str]
            Define the allowed scopes for the new OAuth applications that dictate the user payload of the OAuth user info endpoint. Available scopes are `profile`, `email`, `public_metadata`, `private_metadata`. Provide the requested scopes as a string, separated by spaces.

        public : typing.Optional[bool]
            If true, this client is public and cannot securely store a client secret.
            Only the authorization code flow with proof key for code exchange (PKCE) may be used.
            Public clients cannot be updated to be confidential clients, and vice versa.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplicationWithSecret
            An OAuth application with client secret

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_applications.o_auth_applications_create_new_application(
            name="name",
            callback_url="callback_url",
        )
        """
        _response = self._raw_client.o_auth_applications_create_new_application(
            name=name, callback_url=callback_url, scopes=scopes, public=public, request_options=request_options
        )
        return _response.data

    def o_auth_applications_get_by_id(
        self, oauth_application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OAuthApplication:
        """
        Fetches the OAuth application whose ID matches the provided `id` in the path.

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplication
            An OAuth application

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_applications.o_auth_applications_get_by_id(
            oauth_application_id="oauth_application_id",
        )
        """
        _response = self._raw_client.o_auth_applications_get_by_id(
            oauth_application_id, request_options=request_options
        )
        return _response.data

    def o_auth_applications_delete_by_id(
        self, oauth_application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Deletes the given OAuth application.
        This is not reversible.

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_applications.o_auth_applications_delete_by_id(
            oauth_application_id="oauth_application_id",
        )
        """
        _response = self._raw_client.o_auth_applications_delete_by_id(
            oauth_application_id, request_options=request_options
        )
        return _response.data

    def o_auth_applications_update_application(
        self,
        oauth_application_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        scopes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApplication:
        """
        Updates an existing OAuth application

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application to update

        name : typing.Optional[str]
            The new name of the OAuth application

        callback_url : typing.Optional[str]
            The new callback URL of the OAuth application

        scopes : typing.Optional[str]
            Define the allowed scopes for the new OAuth applications that dictate the user payload of the OAuth user info endpoint. Available scopes are `profile`, `email`, `public_metadata`, `private_metadata`. Provide the requested scopes as a string, separated by spaces.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplication
            An OAuth application

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_applications.o_auth_applications_update_application(
            oauth_application_id="oauth_application_id",
        )
        """
        _response = self._raw_client.o_auth_applications_update_application(
            oauth_application_id, name=name, callback_url=callback_url, scopes=scopes, request_options=request_options
        )
        return _response.data

    def o_auth_applications_rotate_secret(
        self, oauth_application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OAuthApplicationWithSecret:
        """
        Rotates the OAuth application's client secret.
        When the client secret is rotated, make sure to update it in authorized OAuth clients.

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application for which to rotate the client secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplicationWithSecret
            An OAuth application with client secret

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.o_auth_applications.o_auth_applications_rotate_secret(
            oauth_application_id="oauth_application_id",
        )
        """
        _response = self._raw_client.o_auth_applications_rotate_secret(
            oauth_application_id, request_options=request_options
        )
        return _response.data


class AsyncOAuthApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOAuthApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOAuthApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOAuthApplicationsClient
        """
        return self._raw_client

    async def o_auth_applications_list_sorted_by_descending_creation_date(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApplications:
        """
        This request returns the list of OAuth applications for an instance.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The OAuth applications are ordered by descending creation date.
        Most recent OAuth applications will be returned first.

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplications
            A list of OAuth applications

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_applications.o_auth_applications_list_sorted_by_descending_creation_date()


        asyncio.run(main())
        """
        _response = await self._raw_client.o_auth_applications_list_sorted_by_descending_creation_date(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def o_auth_applications_create_new_application(
        self,
        *,
        name: str,
        callback_url: str,
        scopes: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApplicationWithSecret:
        """
        Creates a new OAuth application with the given name and callback URL for an instance.
        The callback URL must be a valid url.
        All URL schemes are allowed such as `http://`, `https://`, `myapp://`, etc...

        Parameters
        ----------
        name : str
            The name of the new OAuth application

        callback_url : str
            The callback URL of the new OAuth application

        scopes : typing.Optional[str]
            Define the allowed scopes for the new OAuth applications that dictate the user payload of the OAuth user info endpoint. Available scopes are `profile`, `email`, `public_metadata`, `private_metadata`. Provide the requested scopes as a string, separated by spaces.

        public : typing.Optional[bool]
            If true, this client is public and cannot securely store a client secret.
            Only the authorization code flow with proof key for code exchange (PKCE) may be used.
            Public clients cannot be updated to be confidential clients, and vice versa.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplicationWithSecret
            An OAuth application with client secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_applications.o_auth_applications_create_new_application(
                name="name",
                callback_url="callback_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.o_auth_applications_create_new_application(
            name=name, callback_url=callback_url, scopes=scopes, public=public, request_options=request_options
        )
        return _response.data

    async def o_auth_applications_get_by_id(
        self, oauth_application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OAuthApplication:
        """
        Fetches the OAuth application whose ID matches the provided `id` in the path.

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplication
            An OAuth application

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_applications.o_auth_applications_get_by_id(
                oauth_application_id="oauth_application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.o_auth_applications_get_by_id(
            oauth_application_id, request_options=request_options
        )
        return _response.data

    async def o_auth_applications_delete_by_id(
        self, oauth_application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Deletes the given OAuth application.
        This is not reversible.

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_applications.o_auth_applications_delete_by_id(
                oauth_application_id="oauth_application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.o_auth_applications_delete_by_id(
            oauth_application_id, request_options=request_options
        )
        return _response.data

    async def o_auth_applications_update_application(
        self,
        oauth_application_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        scopes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthApplication:
        """
        Updates an existing OAuth application

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application to update

        name : typing.Optional[str]
            The new name of the OAuth application

        callback_url : typing.Optional[str]
            The new callback URL of the OAuth application

        scopes : typing.Optional[str]
            Define the allowed scopes for the new OAuth applications that dictate the user payload of the OAuth user info endpoint. Available scopes are `profile`, `email`, `public_metadata`, `private_metadata`. Provide the requested scopes as a string, separated by spaces.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplication
            An OAuth application

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_applications.o_auth_applications_update_application(
                oauth_application_id="oauth_application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.o_auth_applications_update_application(
            oauth_application_id, name=name, callback_url=callback_url, scopes=scopes, request_options=request_options
        )
        return _response.data

    async def o_auth_applications_rotate_secret(
        self, oauth_application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OAuthApplicationWithSecret:
        """
        Rotates the OAuth application's client secret.
        When the client secret is rotated, make sure to update it in authorized OAuth clients.

        Parameters
        ----------
        oauth_application_id : str
            The ID of the OAuth application for which to rotate the client secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthApplicationWithSecret
            An OAuth application with client secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.o_auth_applications.o_auth_applications_rotate_secret(
                oauth_application_id="oauth_application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.o_auth_applications_rotate_secret(
            oauth_application_id, request_options=request_options
        )
        return _response.data
