

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_managed_did_request_document_template import CreateManagedDidRequestDocumentTemplate
from ..types.create_managed_did_response import CreateManagedDidResponse
from ..types.did_operation_response import DidOperationResponse
from ..types.managed_did import ManagedDid
from ..types.managed_did_page import ManagedDidPage
from ..types.update_managed_did_request_action import UpdateManagedDidRequestAction
from .raw_client import AsyncRawDidRegistrarClient, RawDidRegistrarClient


OMIT = typing.cast(typing.Any, ...)


class DidRegistrarClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDidRegistrarClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDidRegistrarClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDidRegistrarClient
        """
        return self._raw_client

    def get_did_registrar_dids(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedDidPage:
        """
        List all DIDs stored in Prism Agent's wallet.
        Return a paginated items ordered by created timestamp.
        If the `limit` parameter is not set, it defaults to 100 items per page.

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedDidPage
            List Prism Agent managed DIDs

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.did_registrar.get_did_registrar_dids()
        """
        _response = self._raw_client.get_did_registrar_dids(offset=offset, limit=limit, request_options=request_options)
        return _response.data

    def post_did_registrar_dids(
        self,
        *,
        document_template: CreateManagedDidRequestDocumentTemplate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateManagedDidResponse:
        """
        Create unpublished DID and store it inside Prism Agent's wallet. The private keys of the DID is
        managed by Prism Agent. The DID can later be published to the VDR using publications endpoint.

        Parameters
        ----------
        document_template : CreateManagedDidRequestDocumentTemplate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateManagedDidResponse
            Created unpublished DID.

        Examples
        --------
        from fern import (
            Arr,
            CreateManagedDidRequestDocumentTemplate,
            FernApi,
            ManagedDidKeyTemplate,
            Purpose,
            Service,
        )

        client = FernApi()
        client.did_registrar.post_did_registrar_dids(
            document_template=CreateManagedDidRequestDocumentTemplate(
                public_keys=[
                    ManagedDidKeyTemplate(
                        id="key-1",
                        purpose=Purpose.AUTHENTICATION,
                    ),
                    ManagedDidKeyTemplate(
                        id="key-1",
                        purpose=Purpose.AUTHENTICATION,
                    ),
                ],
                services=[
                    Service(
                        id="service-1",
                        type="Single(LinkedDomains)",
                        service_endpoint=Arr(),
                    ),
                    Service(
                        id="service-1",
                        type="Single(LinkedDomains)",
                        service_endpoint=Arr(),
                    ),
                ],
                contexts=["contexts", "contexts"],
            ),
        )
        """
        _response = self._raw_client.post_did_registrar_dids(
            document_template=document_template, request_options=request_options
        )
        return _response.data

    def get_did_registrar_dids_didref(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedDid:
        """
        Get DID stored in Prism Agent's wallet

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedDid
            Get Prism Agent managed DID

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.did_registrar.get_did_registrar_dids_didref(
            did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
        )
        """
        _response = self._raw_client.get_did_registrar_dids_didref(did_ref, request_options=request_options)
        return _response.data

    def post_did_registrar_dids_didref_publications(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidOperationResponse:
        """
        Publish the DID stored in Prism Agent's wallet to the VDR.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidOperationResponse
            Publishing DID to the VDR.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.did_registrar.post_did_registrar_dids_didref_publications(
            did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
        )
        """
        _response = self._raw_client.post_did_registrar_dids_didref_publications(
            did_ref, request_options=request_options
        )
        return _response.data

    def post_did_registrar_dids_didref_updates(
        self,
        did_ref: str,
        *,
        actions: typing.Optional[typing.Sequence[UpdateManagedDidRequestAction]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DidOperationResponse:
        """
        Update DID in Prism Agent's wallet and post update operation to the VDR.
        This endpoint updates the DID document from the last confirmed operation.
        Submitting multiple update operations without waiting for confirmation will result in
        some operations being rejected as only one operation is allowed to be appended to the last confirmed operation.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        actions : typing.Optional[typing.Sequence[UpdateManagedDidRequestAction]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidOperationResponse
            DID update operation accepted

        Examples
        --------
        from fern import (
            ActionType,
            Arr,
            FernApi,
            ManagedDidKeyTemplate,
            PatchContextAction,
            Purpose,
            RemoveEntryById,
            Service,
            UpdateManagedDidRequestAction,
            UpdateManagedDidServiceAction,
        )

        client = FernApi()
        client.did_registrar.post_did_registrar_dids_didref_updates(
            did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            actions=[
                UpdateManagedDidRequestAction(
                    action_type=ActionType.ADD_KEY,
                    add_key=ManagedDidKeyTemplate(
                        id="key-1",
                        purpose=Purpose.AUTHENTICATION,
                    ),
                    remove_key=RemoveEntryById(
                        id="id",
                    ),
                    add_service=Service(
                        id="service-1",
                        type="Single(LinkedDomains)",
                        service_endpoint=Arr(),
                    ),
                    remove_service=RemoveEntryById(
                        id="id",
                    ),
                    update_service=UpdateManagedDidServiceAction(
                        id="service-1",
                        type="LinkedDomains",
                    ),
                    patch_context=PatchContextAction(
                        contexts=["contexts", "contexts"],
                    ),
                ),
                UpdateManagedDidRequestAction(
                    action_type=ActionType.ADD_KEY,
                    add_key=ManagedDidKeyTemplate(
                        id="key-1",
                        purpose=Purpose.AUTHENTICATION,
                    ),
                    remove_key=RemoveEntryById(
                        id="id",
                    ),
                    add_service=Service(
                        id="service-1",
                        type="Single(LinkedDomains)",
                        service_endpoint=Arr(),
                    ),
                    remove_service=RemoveEntryById(
                        id="id",
                    ),
                    update_service=UpdateManagedDidServiceAction(
                        id="service-1",
                        type="LinkedDomains",
                    ),
                    patch_context=PatchContextAction(
                        contexts=["contexts", "contexts"],
                    ),
                ),
            ],
        )
        """
        _response = self._raw_client.post_did_registrar_dids_didref_updates(
            did_ref, actions=actions, request_options=request_options
        )
        return _response.data

    def post_did_registrar_dids_didref_deactivations(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidOperationResponse:
        """
        Deactivate DID in Prism Agent's wallet and post deactivate operation to the VDR.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidOperationResponse
            DID deactivation operation accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.did_registrar.post_did_registrar_dids_didref_deactivations(
            did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
        )
        """
        _response = self._raw_client.post_did_registrar_dids_didref_deactivations(
            did_ref, request_options=request_options
        )
        return _response.data


class AsyncDidRegistrarClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDidRegistrarClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDidRegistrarClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDidRegistrarClient
        """
        return self._raw_client

    async def get_did_registrar_dids(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedDidPage:
        """
        List all DIDs stored in Prism Agent's wallet.
        Return a paginated items ordered by created timestamp.
        If the `limit` parameter is not set, it defaults to 100 items per page.

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedDidPage
            List Prism Agent managed DIDs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.did_registrar.get_did_registrar_dids()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_did_registrar_dids(
            offset=offset, limit=limit, request_options=request_options
        )
        return _response.data

    async def post_did_registrar_dids(
        self,
        *,
        document_template: CreateManagedDidRequestDocumentTemplate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateManagedDidResponse:
        """
        Create unpublished DID and store it inside Prism Agent's wallet. The private keys of the DID is
        managed by Prism Agent. The DID can later be published to the VDR using publications endpoint.

        Parameters
        ----------
        document_template : CreateManagedDidRequestDocumentTemplate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateManagedDidResponse
            Created unpublished DID.

        Examples
        --------
        import asyncio

        from fern import (
            Arr,
            AsyncFernApi,
            CreateManagedDidRequestDocumentTemplate,
            ManagedDidKeyTemplate,
            Purpose,
            Service,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.did_registrar.post_did_registrar_dids(
                document_template=CreateManagedDidRequestDocumentTemplate(
                    public_keys=[
                        ManagedDidKeyTemplate(
                            id="key-1",
                            purpose=Purpose.AUTHENTICATION,
                        ),
                        ManagedDidKeyTemplate(
                            id="key-1",
                            purpose=Purpose.AUTHENTICATION,
                        ),
                    ],
                    services=[
                        Service(
                            id="service-1",
                            type="Single(LinkedDomains)",
                            service_endpoint=Arr(),
                        ),
                        Service(
                            id="service-1",
                            type="Single(LinkedDomains)",
                            service_endpoint=Arr(),
                        ),
                    ],
                    contexts=["contexts", "contexts"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_did_registrar_dids(
            document_template=document_template, request_options=request_options
        )
        return _response.data

    async def get_did_registrar_dids_didref(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagedDid:
        """
        Get DID stored in Prism Agent's wallet

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedDid
            Get Prism Agent managed DID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.did_registrar.get_did_registrar_dids_didref(
                did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_did_registrar_dids_didref(did_ref, request_options=request_options)
        return _response.data

    async def post_did_registrar_dids_didref_publications(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidOperationResponse:
        """
        Publish the DID stored in Prism Agent's wallet to the VDR.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidOperationResponse
            Publishing DID to the VDR.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.did_registrar.post_did_registrar_dids_didref_publications(
                did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_did_registrar_dids_didref_publications(
            did_ref, request_options=request_options
        )
        return _response.data

    async def post_did_registrar_dids_didref_updates(
        self,
        did_ref: str,
        *,
        actions: typing.Optional[typing.Sequence[UpdateManagedDidRequestAction]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DidOperationResponse:
        """
        Update DID in Prism Agent's wallet and post update operation to the VDR.
        This endpoint updates the DID document from the last confirmed operation.
        Submitting multiple update operations without waiting for confirmation will result in
        some operations being rejected as only one operation is allowed to be appended to the last confirmed operation.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        actions : typing.Optional[typing.Sequence[UpdateManagedDidRequestAction]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidOperationResponse
            DID update operation accepted

        Examples
        --------
        import asyncio

        from fern import (
            ActionType,
            Arr,
            AsyncFernApi,
            ManagedDidKeyTemplate,
            PatchContextAction,
            Purpose,
            RemoveEntryById,
            Service,
            UpdateManagedDidRequestAction,
            UpdateManagedDidServiceAction,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.did_registrar.post_did_registrar_dids_didref_updates(
                did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
                actions=[
                    UpdateManagedDidRequestAction(
                        action_type=ActionType.ADD_KEY,
                        add_key=ManagedDidKeyTemplate(
                            id="key-1",
                            purpose=Purpose.AUTHENTICATION,
                        ),
                        remove_key=RemoveEntryById(
                            id="id",
                        ),
                        add_service=Service(
                            id="service-1",
                            type="Single(LinkedDomains)",
                            service_endpoint=Arr(),
                        ),
                        remove_service=RemoveEntryById(
                            id="id",
                        ),
                        update_service=UpdateManagedDidServiceAction(
                            id="service-1",
                            type="LinkedDomains",
                        ),
                        patch_context=PatchContextAction(
                            contexts=["contexts", "contexts"],
                        ),
                    ),
                    UpdateManagedDidRequestAction(
                        action_type=ActionType.ADD_KEY,
                        add_key=ManagedDidKeyTemplate(
                            id="key-1",
                            purpose=Purpose.AUTHENTICATION,
                        ),
                        remove_key=RemoveEntryById(
                            id="id",
                        ),
                        add_service=Service(
                            id="service-1",
                            type="Single(LinkedDomains)",
                            service_endpoint=Arr(),
                        ),
                        remove_service=RemoveEntryById(
                            id="id",
                        ),
                        update_service=UpdateManagedDidServiceAction(
                            id="service-1",
                            type="LinkedDomains",
                        ),
                        patch_context=PatchContextAction(
                            contexts=["contexts", "contexts"],
                        ),
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_did_registrar_dids_didref_updates(
            did_ref, actions=actions, request_options=request_options
        )
        return _response.data

    async def post_did_registrar_dids_didref_deactivations(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidOperationResponse:
        """
        Deactivate DID in Prism Agent's wallet and post deactivate operation to the VDR.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidOperationResponse
            DID deactivation operation accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.did_registrar.post_did_registrar_dids_didref_deactivations(
                did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_did_registrar_dids_didref_deactivations(
            did_ref, request_options=request_options
        )
        return _response.data
