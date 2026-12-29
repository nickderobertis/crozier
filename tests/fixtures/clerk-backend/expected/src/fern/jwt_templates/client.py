

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.jwt_template import JwtTemplate
from ..types.jwt_templates_list_all_templates_response import JwtTemplatesListAllTemplatesResponse
from .raw_client import AsyncRawJwtTemplatesClient, RawJwtTemplatesClient


OMIT = typing.cast(typing.Any, ...)


class JwtTemplatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJwtTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJwtTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJwtTemplatesClient
        """
        return self._raw_client

    def jwt_templates_list_all_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JwtTemplatesListAllTemplatesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplatesListAllTemplatesResponse
            List of JWT templates

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jwt_templates.jwt_templates_list_all_templates()
        """
        _response = self._raw_client.jwt_templates_list_all_templates(request_options=request_options)
        return _response.data

    def jwt_templates_create_template(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwtTemplate:
        """
        Create a new JWT template

        Parameters
        ----------
        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplate
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jwt_templates.jwt_templates_create_template()
        """
        _response = self._raw_client.jwt_templates_create_template(
            name=name,
            claims=claims,
            lifetime=lifetime,
            allowed_clock_skew=allowed_clock_skew,
            custom_signing_key=custom_signing_key,
            signing_algorithm=signing_algorithm,
            signing_key=signing_key,
            request_options=request_options,
        )
        return _response.data

    def jwt_templates_get_template_details(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JwtTemplate:
        """
        Retrieve the details of a given JWT template

        Parameters
        ----------
        template_id : str
            JWT Template ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplate
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jwt_templates.jwt_templates_get_template_details(
            template_id="template_id",
        )
        """
        _response = self._raw_client.jwt_templates_get_template_details(template_id, request_options=request_options)
        return _response.data

    def jwt_templates_delete_template_by_id(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """


        Parameters
        ----------
        template_id : str
            JWT Template ID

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
        client.jwt_templates.jwt_templates_delete_template_by_id(
            template_id="template_id",
        )
        """
        _response = self._raw_client.jwt_templates_delete_template_by_id(template_id, request_options=request_options)
        return _response.data

    def jwt_templates_update_template_by_id(
        self,
        template_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwtTemplate:
        """
        Updates an existing JWT template

        Parameters
        ----------
        template_id : str
            The ID of the JWT template to update

        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplate
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jwt_templates.jwt_templates_update_template_by_id(
            template_id="template_id",
        )
        """
        _response = self._raw_client.jwt_templates_update_template_by_id(
            template_id,
            name=name,
            claims=claims,
            lifetime=lifetime,
            allowed_clock_skew=allowed_clock_skew,
            custom_signing_key=custom_signing_key,
            signing_algorithm=signing_algorithm,
            signing_key=signing_key,
            request_options=request_options,
        )
        return _response.data


class AsyncJwtTemplatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJwtTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJwtTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJwtTemplatesClient
        """
        return self._raw_client

    async def jwt_templates_list_all_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JwtTemplatesListAllTemplatesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplatesListAllTemplatesResponse
            List of JWT templates

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jwt_templates.jwt_templates_list_all_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.jwt_templates_list_all_templates(request_options=request_options)
        return _response.data

    async def jwt_templates_create_template(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwtTemplate:
        """
        Create a new JWT template

        Parameters
        ----------
        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplate
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jwt_templates.jwt_templates_create_template()


        asyncio.run(main())
        """
        _response = await self._raw_client.jwt_templates_create_template(
            name=name,
            claims=claims,
            lifetime=lifetime,
            allowed_clock_skew=allowed_clock_skew,
            custom_signing_key=custom_signing_key,
            signing_algorithm=signing_algorithm,
            signing_key=signing_key,
            request_options=request_options,
        )
        return _response.data

    async def jwt_templates_get_template_details(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JwtTemplate:
        """
        Retrieve the details of a given JWT template

        Parameters
        ----------
        template_id : str
            JWT Template ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplate
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jwt_templates.jwt_templates_get_template_details(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.jwt_templates_get_template_details(
            template_id, request_options=request_options
        )
        return _response.data

    async def jwt_templates_delete_template_by_id(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """


        Parameters
        ----------
        template_id : str
            JWT Template ID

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
            await client.jwt_templates.jwt_templates_delete_template_by_id(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.jwt_templates_delete_template_by_id(
            template_id, request_options=request_options
        )
        return _response.data

    async def jwt_templates_update_template_by_id(
        self,
        template_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwtTemplate:
        """
        Updates an existing JWT template

        Parameters
        ----------
        template_id : str
            The ID of the JWT template to update

        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwtTemplate
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jwt_templates.jwt_templates_update_template_by_id(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.jwt_templates_update_template_by_id(
            template_id,
            name=name,
            claims=claims,
            lifetime=lifetime,
            allowed_clock_skew=allowed_clock_skew,
            custom_signing_key=custom_signing_key,
            signing_algorithm=signing_algorithm,
            signing_key=signing_key,
            request_options=request_options,
        )
        return _response.data
