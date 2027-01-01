

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.options import Options
from ..types.presentation_status import PresentationStatus
from ..types.presentation_status_page import PresentationStatusPage
from ..types.proof_request_aux import ProofRequestAux
from ..types.request_presentation_output import RequestPresentationOutput
from .raw_client import AsyncRawPresentProofClient, RawPresentProofClient
from .types.request_presentation_action_action import RequestPresentationActionAction


OMIT = typing.cast(typing.Any, ...)


class PresentProofClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPresentProofClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPresentProofClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPresentProofClient
        """
        return self._raw_client

    def get_all_presentation(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        thid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresentationStatusPage:
        """
        list of presentation statuses

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        thid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationStatusPage
            The list of proof presentation records.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.present_proof.get_all_presentation()
        """
        _response = self._raw_client.get_all_presentation(
            offset=offset, limit=limit, thid=thid, request_options=request_options
        )
        return _response.data

    def request_presentation(
        self,
        *,
        connection_id: str,
        options: typing.Optional[Options] = OMIT,
        proofs: typing.Optional[typing.Sequence[ProofRequestAux]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RequestPresentationOutput:
        """
        Holder presents proof derived from the verifiable credential to verifier.

        Parameters
        ----------
        connection_id : str
            The unique identifier of an established connection between the verifier and the prover.

        options : typing.Optional[Options]

        proofs : typing.Optional[typing.Sequence[ProofRequestAux]]
            The type of proofs requested in the context of this proof presentation request (e.g., VC schema, trusted issuers, etc.)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RequestPresentationOutput
            The proof presentation request was created successfully and will be sent asynchronously to the Prover.

        Examples
        --------
        from fern import FernApi, Options, ProofRequestAux

        client = FernApi()
        client.present_proof.request_presentation(
            connection_id="bc528dc8-69f1-4c5a-a508-5f8019047900",
            options=Options(
                challenge="11c91493-01b3-4c4d-ac36-b336bab5bddf",
                domain="https://example-verifier.com",
            ),
            proofs=[
                ProofRequestAux(
                    schema_id="https://schema.org/Person",
                )
            ],
        )
        """
        _response = self._raw_client.request_presentation(
            connection_id=connection_id, options=options, proofs=proofs, request_options=request_options
        )
        return _response.data

    def get_presentation(
        self, presentation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PresentationStatus:
        """
        Returns an existing presentation record by id.

        Parameters
        ----------
        presentation_id : str
            The unique identifier of the presentation record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationStatus
            The proof presentation record.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.present_proof.get_presentation(
            presentation_id="presentationId",
        )
        """
        _response = self._raw_client.get_presentation(presentation_id, request_options=request_options)
        return _response.data

    def update_presentation(
        self,
        presentation_id: str,
        *,
        action: RequestPresentationActionAction,
        proof_id: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresentationStatus:
        """
        Accept or reject presentation of proof request.

        Parameters
        ----------
        presentation_id : str
            The unique identifier of the presentation record.

        action : RequestPresentationActionAction
            The action to perform on the proof presentation record.

        proof_id : typing.Optional[typing.Sequence[str]]
            The unique identifier of the issue credential record - and hence VC - to use as the prover accepts the presentation request. Only applicable on the prover side when the action is `request-accept`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationStatus
            The proof presentation record was successfully updated.

        Examples
        --------
        from fern.present_proof import RequestPresentationActionAction

        from fern import FernApi

        client = FernApi()
        client.present_proof.update_presentation(
            presentation_id="presentationId",
            action=RequestPresentationActionAction.REQUEST_ACCEPT,
            proof_id=["proofId", "proofId"],
        )
        """
        _response = self._raw_client.update_presentation(
            presentation_id, action=action, proof_id=proof_id, request_options=request_options
        )
        return _response.data


class AsyncPresentProofClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPresentProofClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPresentProofClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPresentProofClient
        """
        return self._raw_client

    async def get_all_presentation(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        thid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresentationStatusPage:
        """
        list of presentation statuses

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        thid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationStatusPage
            The list of proof presentation records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.present_proof.get_all_presentation()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_presentation(
            offset=offset, limit=limit, thid=thid, request_options=request_options
        )
        return _response.data

    async def request_presentation(
        self,
        *,
        connection_id: str,
        options: typing.Optional[Options] = OMIT,
        proofs: typing.Optional[typing.Sequence[ProofRequestAux]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RequestPresentationOutput:
        """
        Holder presents proof derived from the verifiable credential to verifier.

        Parameters
        ----------
        connection_id : str
            The unique identifier of an established connection between the verifier and the prover.

        options : typing.Optional[Options]

        proofs : typing.Optional[typing.Sequence[ProofRequestAux]]
            The type of proofs requested in the context of this proof presentation request (e.g., VC schema, trusted issuers, etc.)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RequestPresentationOutput
            The proof presentation request was created successfully and will be sent asynchronously to the Prover.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Options, ProofRequestAux

        client = AsyncFernApi()


        async def main() -> None:
            await client.present_proof.request_presentation(
                connection_id="bc528dc8-69f1-4c5a-a508-5f8019047900",
                options=Options(
                    challenge="11c91493-01b3-4c4d-ac36-b336bab5bddf",
                    domain="https://example-verifier.com",
                ),
                proofs=[
                    ProofRequestAux(
                        schema_id="https://schema.org/Person",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_presentation(
            connection_id=connection_id, options=options, proofs=proofs, request_options=request_options
        )
        return _response.data

    async def get_presentation(
        self, presentation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PresentationStatus:
        """
        Returns an existing presentation record by id.

        Parameters
        ----------
        presentation_id : str
            The unique identifier of the presentation record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationStatus
            The proof presentation record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.present_proof.get_presentation(
                presentation_id="presentationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_presentation(presentation_id, request_options=request_options)
        return _response.data

    async def update_presentation(
        self,
        presentation_id: str,
        *,
        action: RequestPresentationActionAction,
        proof_id: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresentationStatus:
        """
        Accept or reject presentation of proof request.

        Parameters
        ----------
        presentation_id : str
            The unique identifier of the presentation record.

        action : RequestPresentationActionAction
            The action to perform on the proof presentation record.

        proof_id : typing.Optional[typing.Sequence[str]]
            The unique identifier of the issue credential record - and hence VC - to use as the prover accepts the presentation request. Only applicable on the prover side when the action is `request-accept`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresentationStatus
            The proof presentation record was successfully updated.

        Examples
        --------
        import asyncio

        from fern.present_proof import RequestPresentationActionAction

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.present_proof.update_presentation(
                presentation_id="presentationId",
                action=RequestPresentationActionAction.REQUEST_ACCEPT,
                proof_id=["proofId", "proofId"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_presentation(
            presentation_id, action=action, proof_id=proof_id, request_options=request_options
        )
        return _response.data
