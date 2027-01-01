

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deal_record import DealRecord
from ..types.signed_artifact import SignedArtifact
from .raw_client import AsyncRawSettlementProviderClient, RawSettlementProviderClient
from .types.get_deal_invoice_bundle_response import GetDealInvoiceBundleResponse
from .types.verify_invoice_bundle_response import VerifyInvoiceBundleResponse
from .types.verify_receipt_response import VerifyReceiptResponse


OMIT = typing.cast(typing.Any, ...)


class SettlementProviderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettlementProviderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettlementProviderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettlementProviderClient
        """
        return self._raw_client

    def release_deal_preimage(
        self,
        deal_id: str,
        *,
        success_preimage: str,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DealRecord:
        """
        The requester calls this after confirming the result. Supplying the `success_preimage` allows the provider to settle the success-fee invoice. Optionally the requester can supply `expected_result_hash` for the provider to verify before releasing.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage whose SHA-256 matches the `success_payment_hash` in the deal.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 of the expected result. If supplied, the provider will verify the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DealRecord
            Deal updated; preimage released.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_provider.release_deal_preimage(
            deal_id="deal_id",
            success_preimage="success_preimage",
        )
        """
        _response = self._raw_client.release_deal_preimage(
            deal_id,
            success_preimage=success_preimage,
            expected_result_hash=expected_result_hash,
            request_options=request_options,
        )
        return _response.data

    def mock_pay_deal(
        self, deal_id: str, *, success_preimage: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DealRecord:
        """
        Simulates Lightning payment on both invoice bundle legs. Only available when the node is running in `mock_hold_invoice` payment mode. Used in integration tests and local development to advance deals without a real Lightning node.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage to settle the success-fee invoice.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DealRecord
            Deal record after mock payment.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_provider.mock_pay_deal(
            deal_id="deal_id",
            success_preimage="success_preimage",
        )
        """
        _response = self._raw_client.mock_pay_deal(
            deal_id, success_preimage=success_preimage, request_options=request_options
        )
        return _response.data

    def get_deal_invoice_bundle(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDealInvoiceBundleResponse:
        """
        Returns the signed `invoice_bundle` artifact for a deal that uses Lightning settlement. Contains two BOLT-11 hold invoices: `base_fee` (must be paid before execution) and `success_fee` (settled on success by the requester releasing the preimage).

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDealInvoiceBundleResponse
            Signed invoice bundle artifact.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_provider.get_deal_invoice_bundle(
            deal_id="deal_id",
        )
        """
        _response = self._raw_client.get_deal_invoice_bundle(deal_id, request_options=request_options)
        return _response.data

    def verify_invoice_bundle(
        self,
        *,
        bundle: SignedArtifact,
        quote: SignedArtifact,
        deal: SignedArtifact,
        requester_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerifyInvoiceBundleResponse:
        """
        Verifies the signature on an invoice bundle artifact and validates that it is correctly bound to the provided quote and deal artifacts. Returns a report listing any validation issues found.

        Parameters
        ----------
        bundle : SignedArtifact
            The signed invoice bundle artifact to verify.

        quote : SignedArtifact
            The signed quote artifact the bundle is bound to.

        deal : SignedArtifact
            The signed deal artifact the bundle is bound to.

        requester_id : typing.Optional[str]
            Optional requester ID to verify. If omitted, the check is skipped.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyInvoiceBundleResponse
            Verification report.

        Examples
        --------
        from fern import FernApi, SignedArtifact

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_provider.verify_invoice_bundle(
            bundle=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
            quote=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
            deal=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
        )
        """
        _response = self._raw_client.verify_invoice_bundle(
            bundle=bundle, quote=quote, deal=deal, requester_id=requester_id, request_options=request_options
        )
        return _response.data

    def verify_receipt(
        self, *, receipt: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyReceiptResponse:
        """
        Verifies the BIP340 Schnorr signature and semantic integrity of a `receipt` SignedArtifact. Returns a simple `{valid: bool}` response plus any validation issues.

        Parameters
        ----------
        receipt : SignedArtifact
            The signed receipt artifact to verify.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyReceiptResponse
            Verification result.

        Examples
        --------
        from fern import FernApi, SignedArtifact

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_provider.verify_receipt(
            receipt=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
        )
        """
        _response = self._raw_client.verify_receipt(receipt=receipt, request_options=request_options)
        return _response.data


class AsyncSettlementProviderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettlementProviderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettlementProviderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettlementProviderClient
        """
        return self._raw_client

    async def release_deal_preimage(
        self,
        deal_id: str,
        *,
        success_preimage: str,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DealRecord:
        """
        The requester calls this after confirming the result. Supplying the `success_preimage` allows the provider to settle the success-fee invoice. Optionally the requester can supply `expected_result_hash` for the provider to verify before releasing.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage whose SHA-256 matches the `success_payment_hash` in the deal.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 of the expected result. If supplied, the provider will verify the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DealRecord
            Deal updated; preimage released.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_provider.release_deal_preimage(
                deal_id="deal_id",
                success_preimage="success_preimage",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.release_deal_preimage(
            deal_id,
            success_preimage=success_preimage,
            expected_result_hash=expected_result_hash,
            request_options=request_options,
        )
        return _response.data

    async def mock_pay_deal(
        self, deal_id: str, *, success_preimage: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DealRecord:
        """
        Simulates Lightning payment on both invoice bundle legs. Only available when the node is running in `mock_hold_invoice` payment mode. Used in integration tests and local development to advance deals without a real Lightning node.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage to settle the success-fee invoice.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DealRecord
            Deal record after mock payment.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_provider.mock_pay_deal(
                deal_id="deal_id",
                success_preimage="success_preimage",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mock_pay_deal(
            deal_id, success_preimage=success_preimage, request_options=request_options
        )
        return _response.data

    async def get_deal_invoice_bundle(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDealInvoiceBundleResponse:
        """
        Returns the signed `invoice_bundle` artifact for a deal that uses Lightning settlement. Contains two BOLT-11 hold invoices: `base_fee` (must be paid before execution) and `success_fee` (settled on success by the requester releasing the preimage).

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDealInvoiceBundleResponse
            Signed invoice bundle artifact.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_provider.get_deal_invoice_bundle(
                deal_id="deal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_deal_invoice_bundle(deal_id, request_options=request_options)
        return _response.data

    async def verify_invoice_bundle(
        self,
        *,
        bundle: SignedArtifact,
        quote: SignedArtifact,
        deal: SignedArtifact,
        requester_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerifyInvoiceBundleResponse:
        """
        Verifies the signature on an invoice bundle artifact and validates that it is correctly bound to the provided quote and deal artifacts. Returns a report listing any validation issues found.

        Parameters
        ----------
        bundle : SignedArtifact
            The signed invoice bundle artifact to verify.

        quote : SignedArtifact
            The signed quote artifact the bundle is bound to.

        deal : SignedArtifact
            The signed deal artifact the bundle is bound to.

        requester_id : typing.Optional[str]
            Optional requester ID to verify. If omitted, the check is skipped.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyInvoiceBundleResponse
            Verification report.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SignedArtifact

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_provider.verify_invoice_bundle(
                bundle=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
                quote=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
                deal=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_invoice_bundle(
            bundle=bundle, quote=quote, deal=deal, requester_id=requester_id, request_options=request_options
        )
        return _response.data

    async def verify_receipt(
        self, *, receipt: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyReceiptResponse:
        """
        Verifies the BIP340 Schnorr signature and semantic integrity of a `receipt` SignedArtifact. Returns a simple `{valid: bool}` response plus any validation issues.

        Parameters
        ----------
        receipt : SignedArtifact
            The signed receipt artifact to verify.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyReceiptResponse
            Verification result.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SignedArtifact

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_provider.verify_receipt(
                receipt=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_receipt(receipt=receipt, request_options=request_options)
        return _response.data
