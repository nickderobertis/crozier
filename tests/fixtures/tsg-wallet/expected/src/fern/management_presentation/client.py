

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.presentation_definition import PresentationDefinition
from ..types.scope_dto import ScopeDto
from ..types.verified_credential_status import VerifiedCredentialStatus
from .raw_client import AsyncRawManagementPresentationClient, RawManagementPresentationClient
from .types.presentation_management_controller_get_scopes_request_order import (
    PresentationManagementControllerGetScopesRequestOrder,
)


OMIT = typing.cast(typing.Any, ...)


class ManagementPresentationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementPresentationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementPresentationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementPresentationClient
        """
        return self._raw_client

    def presentation_management_controller_status(
        self,
        *,
        status_list_credential: str,
        status_list_index: str,
        optional_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerifiedCredentialStatus:
        """
        Get the status of a credential

        Parameters
        ----------
        status_list_credential : str

        status_list_index : str

        optional_field : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifiedCredentialStatus


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_presentation.presentation_management_controller_status(
            status_list_credential="credential-identifier-123",
            status_list_index="1",
        )
        """
        _response = self._raw_client.presentation_management_controller_status(
            status_list_credential=status_list_credential,
            status_list_index=status_list_index,
            optional_field=optional_field,
            request_options=request_options,
        )
        return _response.data

    def presentation_management_controller_get_scopes(
        self,
        *,
        order: typing.Optional[PresentationManagementControllerGetScopesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ScopeDto]:
        """
        Get all defined scopes

        Parameters
        ----------
        order : typing.Optional[PresentationManagementControllerGetScopesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ScopeDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_presentation.presentation_management_controller_get_scopes()
        """
        _response = self._raw_client.presentation_management_controller_get_scopes(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def presentation_management_controller_add_scope(
        self,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeDto:
        """
        Add a new scope definition to the wallet

        Parameters
        ----------
        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeDto


        Examples
        --------
        from fern import Constraint, FernApi, InputDescriptor, PresentationDefinition

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_presentation.presentation_management_controller_add_scope(
            alias="nl.tsg.example-scope",
            discriminator="{scopeVar}",
            description="An example scope",
            presentation_definition=PresentationDefinition(
                id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                input_descriptors=[
                    InputDescriptor(
                        id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                        constraints=Constraint(),
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.presentation_management_controller_add_scope(
            alias=alias,
            discriminator=discriminator,
            description=description,
            presentation_definition=presentation_definition,
            request_options=request_options,
        )
        return _response.data

    def presentation_management_controller_update_scope(
        self,
        id: str,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeDto:
        """
        Update an existing scope definition in the wallet

        Parameters
        ----------
        id : str

        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeDto


        Examples
        --------
        from fern import Constraint, FernApi, InputDescriptor, PresentationDefinition

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_presentation.presentation_management_controller_update_scope(
            id="id",
            alias="nl.tsg.example-scope",
            discriminator="{scopeVar}",
            description="An example scope",
            presentation_definition=PresentationDefinition(
                id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                input_descriptors=[
                    InputDescriptor(
                        id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                        constraints=Constraint(),
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.presentation_management_controller_update_scope(
            id,
            alias=alias,
            discriminator=discriminator,
            description=description,
            presentation_definition=presentation_definition,
            request_options=request_options,
        )
        return _response.data

    def presentation_management_controller_delete_scope(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing scope definition from the wallet

        Parameters
        ----------
        id : str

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
        client.management_presentation.presentation_management_controller_delete_scope(
            id="id",
        )
        """
        _response = self._raw_client.presentation_management_controller_delete_scope(
            id, request_options=request_options
        )
        return _response.data


class AsyncManagementPresentationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementPresentationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementPresentationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementPresentationClient
        """
        return self._raw_client

    async def presentation_management_controller_status(
        self,
        *,
        status_list_credential: str,
        status_list_index: str,
        optional_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerifiedCredentialStatus:
        """
        Get the status of a credential

        Parameters
        ----------
        status_list_credential : str

        status_list_index : str

        optional_field : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifiedCredentialStatus


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_presentation.presentation_management_controller_status(
                status_list_credential="credential-identifier-123",
                status_list_index="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.presentation_management_controller_status(
            status_list_credential=status_list_credential,
            status_list_index=status_list_index,
            optional_field=optional_field,
            request_options=request_options,
        )
        return _response.data

    async def presentation_management_controller_get_scopes(
        self,
        *,
        order: typing.Optional[PresentationManagementControllerGetScopesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ScopeDto]:
        """
        Get all defined scopes

        Parameters
        ----------
        order : typing.Optional[PresentationManagementControllerGetScopesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ScopeDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_presentation.presentation_management_controller_get_scopes()


        asyncio.run(main())
        """
        _response = await self._raw_client.presentation_management_controller_get_scopes(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def presentation_management_controller_add_scope(
        self,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeDto:
        """
        Add a new scope definition to the wallet

        Parameters
        ----------
        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeDto


        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            Constraint,
            InputDescriptor,
            PresentationDefinition,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_presentation.presentation_management_controller_add_scope(
                alias="nl.tsg.example-scope",
                discriminator="{scopeVar}",
                description="An example scope",
                presentation_definition=PresentationDefinition(
                    id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                    input_descriptors=[
                        InputDescriptor(
                            id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                            constraints=Constraint(),
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.presentation_management_controller_add_scope(
            alias=alias,
            discriminator=discriminator,
            description=description,
            presentation_definition=presentation_definition,
            request_options=request_options,
        )
        return _response.data

    async def presentation_management_controller_update_scope(
        self,
        id: str,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeDto:
        """
        Update an existing scope definition in the wallet

        Parameters
        ----------
        id : str

        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeDto


        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            Constraint,
            InputDescriptor,
            PresentationDefinition,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_presentation.presentation_management_controller_update_scope(
                id="id",
                alias="nl.tsg.example-scope",
                discriminator="{scopeVar}",
                description="An example scope",
                presentation_definition=PresentationDefinition(
                    id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                    input_descriptors=[
                        InputDescriptor(
                            id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                            constraints=Constraint(),
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.presentation_management_controller_update_scope(
            id,
            alias=alias,
            discriminator=discriminator,
            description=description,
            presentation_definition=presentation_definition,
            request_options=request_options,
        )
        return _response.data

    async def presentation_management_controller_delete_scope(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing scope definition from the wallet

        Parameters
        ----------
        id : str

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
            await client.management_presentation.presentation_management_controller_delete_scope(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.presentation_management_controller_delete_scope(
            id, request_options=request_options
        )
        return _response.data
