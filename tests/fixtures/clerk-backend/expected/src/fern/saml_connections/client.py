

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.saml_connection import SamlConnection
from ..types.saml_connections import SamlConnections
from .raw_client import AsyncRawSamlConnectionsClient, RawSamlConnectionsClient
from .types.saml_connections_beta_create_new_connection_request_attribute_mapping import (
    SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping,
)
from .types.saml_connections_beta_create_new_connection_request_provider import (
    SamlConnectionsBetaCreateNewConnectionRequestProvider,
)
from .types.saml_connections_beta_update_connection_by_id_request_attribute_mapping import (
    SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping,
)


OMIT = typing.cast(typing.Any, ...)


class SamlConnectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSamlConnectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSamlConnectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSamlConnectionsClient
        """
        return self._raw_client

    def saml_connections_beta_get_list(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SamlConnections:
        """
        Returns the list of SAML Connections for an instance.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The SAML Connections are ordered by descending creation date and the most recent will be returned first.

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
        SamlConnections
            A list of SAML Connections

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.saml_connections.saml_connections_beta_get_list()
        """
        _response = self._raw_client.saml_connections_beta_get_list(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def saml_connections_beta_create_new_connection(
        self,
        *,
        name: str,
        domain: str,
        provider: SamlConnectionsBetaCreateNewConnectionRequestProvider,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SamlConnection:
        """
        Create a new SAML Connection.

        Parameters
        ----------
        name : str
            The name to use as a label for this SAML Connection

        domain : str
            The domain of your organization. Sign in flows using an email with this domain, will use this SAML Connection.

        provider : SamlConnectionsBetaCreateNewConnectionRequestProvider
            The IdP provider of the connection.

        idp_entity_id : typing.Optional[str]
            The Entity ID as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The Single-Sign On URL as provided by the IdP

        idp_certificate : typing.Optional[str]
            The X.509 certificate as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping]
            Define the attribute name mapping between Identity Provider and Clerk's user properties

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SamlConnection
            A SAML Connection

        Examples
        --------
        from fern.saml_connections import (
            SamlConnectionsBetaCreateNewConnectionRequestProvider,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.saml_connections.saml_connections_beta_create_new_connection(
            name="name",
            domain="domain",
            provider=SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_CUSTOM,
        )
        """
        _response = self._raw_client.saml_connections_beta_create_new_connection(
            name=name,
            domain=domain,
            provider=provider,
            idp_entity_id=idp_entity_id,
            idp_sso_url=idp_sso_url,
            idp_certificate=idp_certificate,
            idp_metadata_url=idp_metadata_url,
            idp_metadata=idp_metadata,
            attribute_mapping=attribute_mapping,
            request_options=request_options,
        )
        return _response.data

    def saml_connections_beta_get_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SamlConnection:
        """
        Fetches the SAML Connection whose ID matches the provided `saml_connection_id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SamlConnection
            A SAML Connection

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.saml_connections.saml_connections_beta_get_by_id(
            saml_connection_id="saml_connection_id",
        )
        """
        _response = self._raw_client.saml_connections_beta_get_by_id(
            saml_connection_id, request_options=request_options
        )
        return _response.data

    def saml_connections_beta_delete_connection_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Deletes the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to delete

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
        client.saml_connections.saml_connections_beta_delete_connection_by_id(
            saml_connection_id="saml_connection_id",
        )
        """
        _response = self._raw_client.saml_connections_beta_delete_connection_by_id(
            saml_connection_id, request_options=request_options
        )
        return _response.data

    def saml_connections_beta_update_connection_by_id(
        self,
        saml_connection_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping] = OMIT,
        active: typing.Optional[bool] = OMIT,
        sync_user_attributes: typing.Optional[bool] = OMIT,
        allow_subdomains: typing.Optional[bool] = OMIT,
        allow_idp_initiated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SamlConnection:
        """
        Updates the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to update

        name : typing.Optional[str]
            The name of the new SAML Connection

        domain : typing.Optional[str]
            The domain to use for the new SAML Connection

        idp_entity_id : typing.Optional[str]
            The entity id as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The SSO url as provided by the IdP

        idp_certificate : typing.Optional[str]
            The x509 certificated as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties and replaces them

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping]
            Define the atrtibute name mapping between Identity Provider and Clerk's user properties

        active : typing.Optional[bool]
            Activate or de-activate the SAML Connection

        sync_user_attributes : typing.Optional[bool]
            Controls whether to update the user's attributes in each sign-in

        allow_subdomains : typing.Optional[bool]
            Allow users with an email address subdomain to use this connection in order to authenticate

        allow_idp_initiated : typing.Optional[bool]
            Enable or deactivate IdP-initiated flows

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SamlConnection
            A SAML Connection

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.saml_connections.saml_connections_beta_update_connection_by_id(
            saml_connection_id="saml_connection_id",
        )
        """
        _response = self._raw_client.saml_connections_beta_update_connection_by_id(
            saml_connection_id,
            name=name,
            domain=domain,
            idp_entity_id=idp_entity_id,
            idp_sso_url=idp_sso_url,
            idp_certificate=idp_certificate,
            idp_metadata_url=idp_metadata_url,
            idp_metadata=idp_metadata,
            attribute_mapping=attribute_mapping,
            active=active,
            sync_user_attributes=sync_user_attributes,
            allow_subdomains=allow_subdomains,
            allow_idp_initiated=allow_idp_initiated,
            request_options=request_options,
        )
        return _response.data


class AsyncSamlConnectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSamlConnectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSamlConnectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSamlConnectionsClient
        """
        return self._raw_client

    async def saml_connections_beta_get_list(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SamlConnections:
        """
        Returns the list of SAML Connections for an instance.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The SAML Connections are ordered by descending creation date and the most recent will be returned first.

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
        SamlConnections
            A list of SAML Connections

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.saml_connections.saml_connections_beta_get_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.saml_connections_beta_get_list(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def saml_connections_beta_create_new_connection(
        self,
        *,
        name: str,
        domain: str,
        provider: SamlConnectionsBetaCreateNewConnectionRequestProvider,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SamlConnection:
        """
        Create a new SAML Connection.

        Parameters
        ----------
        name : str
            The name to use as a label for this SAML Connection

        domain : str
            The domain of your organization. Sign in flows using an email with this domain, will use this SAML Connection.

        provider : SamlConnectionsBetaCreateNewConnectionRequestProvider
            The IdP provider of the connection.

        idp_entity_id : typing.Optional[str]
            The Entity ID as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The Single-Sign On URL as provided by the IdP

        idp_certificate : typing.Optional[str]
            The X.509 certificate as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping]
            Define the attribute name mapping between Identity Provider and Clerk's user properties

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SamlConnection
            A SAML Connection

        Examples
        --------
        import asyncio

        from fern.saml_connections import (
            SamlConnectionsBetaCreateNewConnectionRequestProvider,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.saml_connections.saml_connections_beta_create_new_connection(
                name="name",
                domain="domain",
                provider=SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_CUSTOM,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.saml_connections_beta_create_new_connection(
            name=name,
            domain=domain,
            provider=provider,
            idp_entity_id=idp_entity_id,
            idp_sso_url=idp_sso_url,
            idp_certificate=idp_certificate,
            idp_metadata_url=idp_metadata_url,
            idp_metadata=idp_metadata,
            attribute_mapping=attribute_mapping,
            request_options=request_options,
        )
        return _response.data

    async def saml_connections_beta_get_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SamlConnection:
        """
        Fetches the SAML Connection whose ID matches the provided `saml_connection_id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SamlConnection
            A SAML Connection

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.saml_connections.saml_connections_beta_get_by_id(
                saml_connection_id="saml_connection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.saml_connections_beta_get_by_id(
            saml_connection_id, request_options=request_options
        )
        return _response.data

    async def saml_connections_beta_delete_connection_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Deletes the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to delete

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
            await client.saml_connections.saml_connections_beta_delete_connection_by_id(
                saml_connection_id="saml_connection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.saml_connections_beta_delete_connection_by_id(
            saml_connection_id, request_options=request_options
        )
        return _response.data

    async def saml_connections_beta_update_connection_by_id(
        self,
        saml_connection_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping] = OMIT,
        active: typing.Optional[bool] = OMIT,
        sync_user_attributes: typing.Optional[bool] = OMIT,
        allow_subdomains: typing.Optional[bool] = OMIT,
        allow_idp_initiated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SamlConnection:
        """
        Updates the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to update

        name : typing.Optional[str]
            The name of the new SAML Connection

        domain : typing.Optional[str]
            The domain to use for the new SAML Connection

        idp_entity_id : typing.Optional[str]
            The entity id as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The SSO url as provided by the IdP

        idp_certificate : typing.Optional[str]
            The x509 certificated as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties and replaces them

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping]
            Define the atrtibute name mapping between Identity Provider and Clerk's user properties

        active : typing.Optional[bool]
            Activate or de-activate the SAML Connection

        sync_user_attributes : typing.Optional[bool]
            Controls whether to update the user's attributes in each sign-in

        allow_subdomains : typing.Optional[bool]
            Allow users with an email address subdomain to use this connection in order to authenticate

        allow_idp_initiated : typing.Optional[bool]
            Enable or deactivate IdP-initiated flows

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SamlConnection
            A SAML Connection

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.saml_connections.saml_connections_beta_update_connection_by_id(
                saml_connection_id="saml_connection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.saml_connections_beta_update_connection_by_id(
            saml_connection_id,
            name=name,
            domain=domain,
            idp_entity_id=idp_entity_id,
            idp_sso_url=idp_sso_url,
            idp_certificate=idp_certificate,
            idp_metadata_url=idp_metadata_url,
            idp_metadata=idp_metadata,
            attribute_mapping=attribute_mapping,
            active=active,
            sync_user_attributes=sync_user_attributes,
            allow_subdomains=allow_subdomains,
            allow_idp_initiated=allow_idp_initiated,
            request_options=request_options,
        )
        return _response.data
