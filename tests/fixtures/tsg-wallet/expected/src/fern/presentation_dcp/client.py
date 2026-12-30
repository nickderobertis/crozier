

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.presentation_definition import PresentationDefinition
from ..types.presentation_response_message import PresentationResponseMessage
from ..types.verifiable_presentation import VerifiablePresentation
from .raw_client import AsyncRawPresentationDcpClient, RawPresentationDcpClient
from .types.dcp_holder_management_controller_create_si_token_response import (
    DcpHolderManagementControllerCreateSiTokenResponse,
)


OMIT = typing.cast(typing.Any, ...)


class PresentationDcpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPresentationDcpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPresentationDcpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPresentationDcpClient
        """
        return self._raw_client

    def dcp_holder_controller_presentation_query(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        presentation_definition: typing.Optional[PresentationDefinition] = OMIT,
        scope: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresentationResponseMessage:
        """
        Request a presentation with a SIOP-token and a PresentationQueryMessage

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        presentation_definition : typing.Optional[PresentationDefinition]

        scope : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationResponseMessage


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.presentation_dcp.dcp_holder_controller_presentation_query(
            context=["@context"],
            type="PresentationQueryMessage",
        )
        """
        _response = self._raw_client.dcp_holder_controller_presentation_query(
            context=context,
            type=type,
            presentation_definition=presentation_definition,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    def dcp_holder_management_controller_create_si_token(
        self, *, audience: str, scope: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DcpHolderManagementControllerCreateSiTokenResponse:
        """
        Generates a SIOP token for the provided audience to allow it to request presentations

        Parameters
        ----------
        audience : str

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DcpHolderManagementControllerCreateSiTokenResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.presentation_dcp.dcp_holder_management_controller_create_si_token(
            audience="audience",
            scope="scope",
        )
        """
        _response = self._raw_client.dcp_holder_management_controller_create_si_token(
            audience=audience, scope=scope, request_options=request_options
        )
        return _response.data

    def dcp_verifier_management_controller_verify(
        self,
        *,
        presentation_definition: PresentationDefinition,
        scope: str,
        holder_id_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VerifiablePresentation]:
        """
        Request a new DCP presentation flow to start as verifier, based on a presentation defintion and a holder SIOP token

        Parameters
        ----------
        presentation_definition : PresentationDefinition

        scope : str

        holder_id_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VerifiablePresentation]


        Examples
        --------
        from fern import Constraint, FernApi, InputDescriptor, PresentationDefinition

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.presentation_dcp.dcp_verifier_management_controller_verify(
            presentation_definition=PresentationDefinition(
                id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                input_descriptors=[
                    InputDescriptor(
                        id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                        constraints=Constraint(),
                    )
                ],
            ),
            scope="scope",
            holder_id_token="holderIdToken",
        )
        """
        _response = self._raw_client.dcp_verifier_management_controller_verify(
            presentation_definition=presentation_definition,
            scope=scope,
            holder_id_token=holder_id_token,
            request_options=request_options,
        )
        return _response.data


class AsyncPresentationDcpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPresentationDcpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPresentationDcpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPresentationDcpClient
        """
        return self._raw_client

    async def dcp_holder_controller_presentation_query(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        presentation_definition: typing.Optional[PresentationDefinition] = OMIT,
        scope: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresentationResponseMessage:
        """
        Request a presentation with a SIOP-token and a PresentationQueryMessage

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        presentation_definition : typing.Optional[PresentationDefinition]

        scope : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationResponseMessage


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presentation_dcp.dcp_holder_controller_presentation_query(
                context=["@context"],
                type="PresentationQueryMessage",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_holder_controller_presentation_query(
            context=context,
            type=type,
            presentation_definition=presentation_definition,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    async def dcp_holder_management_controller_create_si_token(
        self, *, audience: str, scope: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DcpHolderManagementControllerCreateSiTokenResponse:
        """
        Generates a SIOP token for the provided audience to allow it to request presentations

        Parameters
        ----------
        audience : str

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DcpHolderManagementControllerCreateSiTokenResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presentation_dcp.dcp_holder_management_controller_create_si_token(
                audience="audience",
                scope="scope",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_holder_management_controller_create_si_token(
            audience=audience, scope=scope, request_options=request_options
        )
        return _response.data

    async def dcp_verifier_management_controller_verify(
        self,
        *,
        presentation_definition: PresentationDefinition,
        scope: str,
        holder_id_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VerifiablePresentation]:
        """
        Request a new DCP presentation flow to start as verifier, based on a presentation defintion and a holder SIOP token

        Parameters
        ----------
        presentation_definition : PresentationDefinition

        scope : str

        holder_id_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VerifiablePresentation]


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
            await client.presentation_dcp.dcp_verifier_management_controller_verify(
                presentation_definition=PresentationDefinition(
                    id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                    input_descriptors=[
                        InputDescriptor(
                            id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                            constraints=Constraint(),
                        )
                    ],
                ),
                scope="scope",
                holder_id_token="holderIdToken",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_verifier_management_controller_verify(
            presentation_definition=presentation_definition,
            scope=scope,
            holder_id_token=holder_id_token,
            request_options=request_options,
        )
        return _response.data
