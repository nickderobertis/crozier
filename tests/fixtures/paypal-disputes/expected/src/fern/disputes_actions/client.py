

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address_portable import AddressPortable
from ..types.buyer_escalation_reason import BuyerEscalationReason
from ..types.escalate_response import EscalateResponse
from ..types.money import Money
from ..types.offer_type import OfferType
from ..types.subsequent_action import SubsequentAction
from .raw_client import AsyncRawDisputesActionsClient, RawDisputesActionsClient
from .types.adjudicate_adjudication_outcome import AdjudicateAdjudicationOutcome
from .types.require_evidence_action import RequireEvidenceAction


OMIT = typing.cast(typing.Any, ...)


class DisputesActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDisputesActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDisputesActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDisputesActionsClient
        """
        return self._raw_client

    def disputes_provide_evidence(
        self,
        id: str,
        *,
        evidence_file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Provides evidence for a dispute, by ID. A merchant can provide evidence for disputes with the <code>WAITING_FOR_SELLER_RESPONSE</code> status while customers can provide evidence for disputes with the <code>WAITING_FOR_BUYER_RESPONSE</code> status. Evidence can be a proof of delivery or proof of refund document or notes, which can include logs. A proof of delivery document includes a tracking number while a proof of refund document includes a refund ID. For other evidence type, notes and documents can be given. Evidences requested from you can be found by checking the type of evidence for the corresponding source under the evidence section of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response. The source will be <code>REQUESTED_FROM_SELLER</code> for evidences requested from the merchant while it will be <code>REQUESTED_FROM_BUYER</code> for evidences requested from the customer. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.<br/>To make this request, specify the evidence in the JSON request body and use the <code>provide-evidence</code> link in the <a href="/docs/api/reference/api-responses/#hateoas-links/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response. In case the link is not present in the response, you can't provide evidence for the dispute. For information about dispute reasons, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#dispute-reasons">dispute reasons</a>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        evidence_file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_provide_evidence(
            id="id",
        )
        """
        _response = self._raw_client.disputes_provide_evidence(
            id, evidence_file=evidence_file, request_options=request_options
        )
        return _response.data

    def disputes_appeal(
        self,
        id: str,
        *,
        evidence_file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Appeals a dispute, by ID. To appeal a dispute, use the <code>appeal</code> link in the <a href="/docs/api/reference/api-responses/#hateoas-links/">HATEOAS links</a> from the show dispute details response. If this link does not appear, you cannot appeal the dispute. Submit new evidence as a document or notes in the JSON request body. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.<br/>To make this request, specify the dispute ID in the URI and specify the evidence in the JSON request body. For information about dispute reasons, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#dispute-reasons">dispute reasons</a>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        evidence_file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_appeal(
            id="id",
        )
        """
        _response = self._raw_client.disputes_appeal(id, evidence_file=evidence_file, request_options=request_options)
        return _response.data

    def disputes_accept_claim(
        self,
        id: str,
        *,
        accept_claim_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Accepts liability for a claim, by ID. When you accept liability for a claim, the dispute closes in the customer’s favor and PayPal automatically refunds money to the customer from the merchant's account. Allowed accept_claim_type values for the request is available in dispute details <a href="/docs/api/customer-disputes/v1/#definition-allowed_response_options">allowed response options</a> object.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        accept_claim_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_accept_claim(
            id="id",
        )
        """
        _response = self._raw_client.disputes_accept_claim(
            id, accept_claim_document=accept_claim_document, request_options=request_options
        )
        return _response.data

    def disputes_adjudicate(
        self,
        id: str,
        *,
        adjudication_outcome: AdjudicateAdjudicationOutcome,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        <blockquote><strong>Important:</strong> This method is for sandbox use only.</blockquote> Settles a dispute in either the customer's or merchant's favor. Merchants can make this call in the sandbox to complete end-to-end dispute resolution testing, which mimics the dispute resolution that PayPal agents normally complete. To make this call, the dispute <code>status</code> must be <code>UNDER_REVIEW</code> and <code>adjudicate</code> link  should be available in the <a href="/docs/api/customer-disputes/v1/#disputes_get!c=200&path=links&t=response/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        adjudication_outcome : AdjudicateAdjudicationOutcome
            The outcome of the adjudication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern.disputes_actions import AdjudicateAdjudicationOutcome

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_adjudicate(
            id="id",
            adjudication_outcome=AdjudicateAdjudicationOutcome.BUYER_FAVOR,
        )
        """
        _response = self._raw_client.disputes_adjudicate(
            id, adjudication_outcome=adjudication_outcome, request_options=request_options
        )
        return _response.data

    def disputes_require_evidence(
        self, id: str, *, action: RequireEvidenceAction, request_options: typing.Optional[RequestOptions] = None
    ) -> SubsequentAction:
        """
        <blockquote><strong>Important:</strong> This method is for sandbox use only.</blockquote> Updates the status of a dispute, by ID, from <code>UNDER_REVIEW</code> to either:<ul><li><code>WAITING_FOR_BUYER_RESPONSE</code></li><li><code>WAITING_FOR_SELLER_RESPONSE</code></li></ul>This status change enables either the customer or merchant to submit evidence for the dispute. To make this call, the dispute <code>status</code> must be <code>UNDER_REVIEW</code> and <code>require-evidence</code> link  should be available in the <a href="/docs/api/customer-disputes/v1/#disputes_get!c=200&path=links&t=response/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response. Specify an <code>action</code> value in the JSON request body to indicate whether the status change enables the customer or merchant to submit evidence:<table><thead><tr align="left"><th>If <code>action</code> is</th><th>The <code>status</code> updates to</th></tr></thead><tbody><tr><td><code>BUYER_EVIDENCE</code></td><td> <code>WAITING_FOR_BUYER_RESPONSE</code></td></tr><tr><td><code>SELLER_EVIDENCE</code></td><td> <code>WAITING_FOR_SELLER_RESPONSE</code></td></tr></tbody></table>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        action : RequireEvidenceAction
            The action. Indicates whether the state change enables the customer or merchant to submit evidence.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern.disputes_actions import RequireEvidenceAction

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_require_evidence(
            id="id",
            action=RequireEvidenceAction.BUYER_EVIDENCE,
        )
        """
        _response = self._raw_client.disputes_require_evidence(id, action=action, request_options=request_options)
        return _response.data

    def disputes_escalate(
        self,
        id: str,
        *,
        note: typing.Optional[str] = OMIT,
        buyer_escalation_reason: typing.Optional[BuyerEscalationReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EscalateResponse:
        """
        Escalates the dispute, by ID, to a PayPal claim. To make this call, the stage in the dispute lifecycle must be `INQUIRY`.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : typing.Optional[str]
            The notes about the escalation of the dispute to a claim.

        buyer_escalation_reason : typing.Optional[BuyerEscalationReason]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EscalateResponse
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_escalate(
            id="id",
        )
        """
        _response = self._raw_client.disputes_escalate(
            id, note=note, buyer_escalation_reason=buyer_escalation_reason, request_options=request_options
        )
        return _response.data

    def disputes_send_message(
        self,
        id: str,
        *,
        message_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Sends a message about a dispute, by ID, to the other party in the dispute. Merchants and customers can only send messages if the `dispute_life_cycle_stage` value is `INQUIRY`. For constraints and rules regarding documents that can be attached as part of the message, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>. To send a message, use the <code>send-message</code> link in the <a href="/docs/api/reference/api-responses/#hateoas-links/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response and specify the message in the JSON request body. In case the link is not present in the response you can't send a message on the dispute.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        message_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_send_message(
            id="id",
        )
        """
        _response = self._raw_client.disputes_send_message(
            id, message_document=message_document, request_options=request_options
        )
        return _response.data

    def disputes_make_offer(
        self,
        id: str,
        *,
        note: str,
        offer_type: OfferType,
        offer_amount: typing.Optional[Money] = OMIT,
        return_shipping_address: typing.Optional[AddressPortable] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Makes an offer to the other party to resolve a dispute, by ID. To make this call, the stage in the dispute lifecycle must be `INQUIRY`. If the customer accepts the offer, PayPal automatically makes a refund. Allowed offer_type values for the request is available in dispute details <a href="/docs/api/customer-disputes/v1/#definition-allowed_response_options">allowed response options</a> object.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : str
            The merchant's notes about the offer.

        offer_type : OfferType

        offer_amount : typing.Optional[Money]
            The amount proposed to resolve the dispute.

        return_shipping_address : typing.Optional[AddressPortable]
            The return address for the item. Required when the customer must return an item to the merchant for the <code>MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED</code> dispute reason, especially if the refund amount is less than the dispute amount.

        invoice_id : typing.Optional[str]
            The merchant-provided ID of the invoice for the refund. This optional value maps the refund to an invoice ID in the merchant's system.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi, Money, OfferType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_make_offer(
            id="id",
            note="Offer refund with replacement item.",
            offer_amount=Money(
                currency_code="USD",
                value="23",
            ),
            offer_type=OfferType.REFUND_WITH_REPLACEMENT,
        )
        """
        _response = self._raw_client.disputes_make_offer(
            id,
            note=note,
            offer_type=offer_type,
            offer_amount=offer_amount,
            return_shipping_address=return_shipping_address,
            invoice_id=invoice_id,
            request_options=request_options,
        )
        return _response.data

    def disputes_accept_offer(
        self, id: str, *, note: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SubsequentAction:
        """
        The customer accepts the offer from merchant to resolve a dispute, by ID. PayPal automatically refunds the amount proposed by merchant to the customer.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : typing.Optional[str]
            The customer notes about accepting of offer. PayPal can but the merchant cannot view these notes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_accept_offer(
            id="id",
            note="I am ok with the refund offered.",
        )
        """
        _response = self._raw_client.disputes_accept_offer(id, note=note, request_options=request_options)
        return _response.data

    def disputes_deny_offer(
        self, id: str, *, note: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SubsequentAction:
        """
        Denies an offer that the merchant proposes for a dispute, by ID.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : str
            The customer notes about the denial of offer. PayPal can but the merchant cannot view these notes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_deny_offer(
            id="id",
            note="refund offer is very low.",
        )
        """
        _response = self._raw_client.disputes_deny_offer(id, note=note, request_options=request_options)
        return _response.data

    def disputes_acknowledge_return_item(
        self,
        id: str,
        *,
        acknowledgement_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Acknowledges that the customer returned an item for a dispute, by ID. A merchant can make this request for disputes with the `MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED` reason. Allowed acknowledgement_type values for the request is available in dispute details <a href="/docs/api/customer-disputes/v1/#definition-allowed_response_options">allowed response options</a> object. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        acknowledgement_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_acknowledge_return_item(
            id="id",
        )
        """
        _response = self._raw_client.disputes_acknowledge_return_item(
            id, acknowledgement_document=acknowledgement_document, request_options=request_options
        )
        return _response.data

    def disputes_provide_supporting_info(
        self,
        id: str,
        *,
        supporting_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Provides supporting information for a dispute, by ID. A merchant or buyer can make this request for disputes if they find the `provide-supporting-info` link in the HATEOAS links in the list disputes response. The party can provide the supporting information to PayPal to defend themselves only when the `dispute_life_cycle_stage` is `CHARGEBACK`, `PRE_ARBITRATION`, or `ARBITRATION`. They can provide a note that describes their part with details or upload any supporting documents to support their side. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.<br/>To make this request, specify the dispute ID in the URI and specify the notes in the JSON request body. This method differs from the provide evidence method which supports only multipart request, where PayPal asks the concerned party for evidence.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        supporting_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes_actions.disputes_provide_supporting_info(
            id="id",
        )
        """
        _response = self._raw_client.disputes_provide_supporting_info(
            id, supporting_document=supporting_document, request_options=request_options
        )
        return _response.data


class AsyncDisputesActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDisputesActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDisputesActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDisputesActionsClient
        """
        return self._raw_client

    async def disputes_provide_evidence(
        self,
        id: str,
        *,
        evidence_file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Provides evidence for a dispute, by ID. A merchant can provide evidence for disputes with the <code>WAITING_FOR_SELLER_RESPONSE</code> status while customers can provide evidence for disputes with the <code>WAITING_FOR_BUYER_RESPONSE</code> status. Evidence can be a proof of delivery or proof of refund document or notes, which can include logs. A proof of delivery document includes a tracking number while a proof of refund document includes a refund ID. For other evidence type, notes and documents can be given. Evidences requested from you can be found by checking the type of evidence for the corresponding source under the evidence section of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response. The source will be <code>REQUESTED_FROM_SELLER</code> for evidences requested from the merchant while it will be <code>REQUESTED_FROM_BUYER</code> for evidences requested from the customer. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.<br/>To make this request, specify the evidence in the JSON request body and use the <code>provide-evidence</code> link in the <a href="/docs/api/reference/api-responses/#hateoas-links/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response. In case the link is not present in the response, you can't provide evidence for the dispute. For information about dispute reasons, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#dispute-reasons">dispute reasons</a>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        evidence_file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_provide_evidence(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_provide_evidence(
            id, evidence_file=evidence_file, request_options=request_options
        )
        return _response.data

    async def disputes_appeal(
        self,
        id: str,
        *,
        evidence_file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Appeals a dispute, by ID. To appeal a dispute, use the <code>appeal</code> link in the <a href="/docs/api/reference/api-responses/#hateoas-links/">HATEOAS links</a> from the show dispute details response. If this link does not appear, you cannot appeal the dispute. Submit new evidence as a document or notes in the JSON request body. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.<br/>To make this request, specify the dispute ID in the URI and specify the evidence in the JSON request body. For information about dispute reasons, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#dispute-reasons">dispute reasons</a>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        evidence_file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_appeal(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_appeal(
            id, evidence_file=evidence_file, request_options=request_options
        )
        return _response.data

    async def disputes_accept_claim(
        self,
        id: str,
        *,
        accept_claim_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Accepts liability for a claim, by ID. When you accept liability for a claim, the dispute closes in the customer’s favor and PayPal automatically refunds money to the customer from the merchant's account. Allowed accept_claim_type values for the request is available in dispute details <a href="/docs/api/customer-disputes/v1/#definition-allowed_response_options">allowed response options</a> object.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        accept_claim_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_accept_claim(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_accept_claim(
            id, accept_claim_document=accept_claim_document, request_options=request_options
        )
        return _response.data

    async def disputes_adjudicate(
        self,
        id: str,
        *,
        adjudication_outcome: AdjudicateAdjudicationOutcome,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        <blockquote><strong>Important:</strong> This method is for sandbox use only.</blockquote> Settles a dispute in either the customer's or merchant's favor. Merchants can make this call in the sandbox to complete end-to-end dispute resolution testing, which mimics the dispute resolution that PayPal agents normally complete. To make this call, the dispute <code>status</code> must be <code>UNDER_REVIEW</code> and <code>adjudicate</code> link  should be available in the <a href="/docs/api/customer-disputes/v1/#disputes_get!c=200&path=links&t=response/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        adjudication_outcome : AdjudicateAdjudicationOutcome
            The outcome of the adjudication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern.disputes_actions import AdjudicateAdjudicationOutcome

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_adjudicate(
                id="id",
                adjudication_outcome=AdjudicateAdjudicationOutcome.BUYER_FAVOR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_adjudicate(
            id, adjudication_outcome=adjudication_outcome, request_options=request_options
        )
        return _response.data

    async def disputes_require_evidence(
        self, id: str, *, action: RequireEvidenceAction, request_options: typing.Optional[RequestOptions] = None
    ) -> SubsequentAction:
        """
        <blockquote><strong>Important:</strong> This method is for sandbox use only.</blockquote> Updates the status of a dispute, by ID, from <code>UNDER_REVIEW</code> to either:<ul><li><code>WAITING_FOR_BUYER_RESPONSE</code></li><li><code>WAITING_FOR_SELLER_RESPONSE</code></li></ul>This status change enables either the customer or merchant to submit evidence for the dispute. To make this call, the dispute <code>status</code> must be <code>UNDER_REVIEW</code> and <code>require-evidence</code> link  should be available in the <a href="/docs/api/customer-disputes/v1/#disputes_get!c=200&path=links&t=response/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response. Specify an <code>action</code> value in the JSON request body to indicate whether the status change enables the customer or merchant to submit evidence:<table><thead><tr align="left"><th>If <code>action</code> is</th><th>The <code>status</code> updates to</th></tr></thead><tbody><tr><td><code>BUYER_EVIDENCE</code></td><td> <code>WAITING_FOR_BUYER_RESPONSE</code></td></tr><tr><td><code>SELLER_EVIDENCE</code></td><td> <code>WAITING_FOR_SELLER_RESPONSE</code></td></tr></tbody></table>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        action : RequireEvidenceAction
            The action. Indicates whether the state change enables the customer or merchant to submit evidence.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern.disputes_actions import RequireEvidenceAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_require_evidence(
                id="id",
                action=RequireEvidenceAction.BUYER_EVIDENCE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_require_evidence(id, action=action, request_options=request_options)
        return _response.data

    async def disputes_escalate(
        self,
        id: str,
        *,
        note: typing.Optional[str] = OMIT,
        buyer_escalation_reason: typing.Optional[BuyerEscalationReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EscalateResponse:
        """
        Escalates the dispute, by ID, to a PayPal claim. To make this call, the stage in the dispute lifecycle must be `INQUIRY`.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : typing.Optional[str]
            The notes about the escalation of the dispute to a claim.

        buyer_escalation_reason : typing.Optional[BuyerEscalationReason]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EscalateResponse
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_escalate(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_escalate(
            id, note=note, buyer_escalation_reason=buyer_escalation_reason, request_options=request_options
        )
        return _response.data

    async def disputes_send_message(
        self,
        id: str,
        *,
        message_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Sends a message about a dispute, by ID, to the other party in the dispute. Merchants and customers can only send messages if the `dispute_life_cycle_stage` value is `INQUIRY`. For constraints and rules regarding documents that can be attached as part of the message, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>. To send a message, use the <code>send-message</code> link in the <a href="/docs/api/reference/api-responses/#hateoas-links/">HATEOAS links</a> of the <a href="/docs/api/customer-disputes/v1/#disputes_get">show dispute details</a> response and specify the message in the JSON request body. In case the link is not present in the response you can't send a message on the dispute.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        message_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_send_message(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_send_message(
            id, message_document=message_document, request_options=request_options
        )
        return _response.data

    async def disputes_make_offer(
        self,
        id: str,
        *,
        note: str,
        offer_type: OfferType,
        offer_amount: typing.Optional[Money] = OMIT,
        return_shipping_address: typing.Optional[AddressPortable] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Makes an offer to the other party to resolve a dispute, by ID. To make this call, the stage in the dispute lifecycle must be `INQUIRY`. If the customer accepts the offer, PayPal automatically makes a refund. Allowed offer_type values for the request is available in dispute details <a href="/docs/api/customer-disputes/v1/#definition-allowed_response_options">allowed response options</a> object.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : str
            The merchant's notes about the offer.

        offer_type : OfferType

        offer_amount : typing.Optional[Money]
            The amount proposed to resolve the dispute.

        return_shipping_address : typing.Optional[AddressPortable]
            The return address for the item. Required when the customer must return an item to the merchant for the <code>MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED</code> dispute reason, especially if the refund amount is less than the dispute amount.

        invoice_id : typing.Optional[str]
            The merchant-provided ID of the invoice for the refund. This optional value maps the refund to an invoice ID in the merchant's system.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Money, OfferType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_make_offer(
                id="id",
                note="Offer refund with replacement item.",
                offer_amount=Money(
                    currency_code="USD",
                    value="23",
                ),
                offer_type=OfferType.REFUND_WITH_REPLACEMENT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_make_offer(
            id,
            note=note,
            offer_type=offer_type,
            offer_amount=offer_amount,
            return_shipping_address=return_shipping_address,
            invoice_id=invoice_id,
            request_options=request_options,
        )
        return _response.data

    async def disputes_accept_offer(
        self, id: str, *, note: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SubsequentAction:
        """
        The customer accepts the offer from merchant to resolve a dispute, by ID. PayPal automatically refunds the amount proposed by merchant to the customer.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : typing.Optional[str]
            The customer notes about accepting of offer. PayPal can but the merchant cannot view these notes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_accept_offer(
                id="id",
                note="I am ok with the refund offered.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_accept_offer(id, note=note, request_options=request_options)
        return _response.data

    async def disputes_deny_offer(
        self, id: str, *, note: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SubsequentAction:
        """
        Denies an offer that the merchant proposes for a dispute, by ID.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        note : str
            The customer notes about the denial of offer. PayPal can but the merchant cannot view these notes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_deny_offer(
                id="id",
                note="refund offer is very low.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_deny_offer(id, note=note, request_options=request_options)
        return _response.data

    async def disputes_acknowledge_return_item(
        self,
        id: str,
        *,
        acknowledgement_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Acknowledges that the customer returned an item for a dispute, by ID. A merchant can make this request for disputes with the `MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED` reason. Allowed acknowledgement_type values for the request is available in dispute details <a href="/docs/api/customer-disputes/v1/#definition-allowed_response_options">allowed response options</a> object. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        acknowledgement_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_acknowledge_return_item(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_acknowledge_return_item(
            id, acknowledgement_document=acknowledgement_document, request_options=request_options
        )
        return _response.data

    async def disputes_provide_supporting_info(
        self,
        id: str,
        *,
        supporting_document: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsequentAction:
        """
        Provides supporting information for a dispute, by ID. A merchant or buyer can make this request for disputes if they find the `provide-supporting-info` link in the HATEOAS links in the list disputes response. The party can provide the supporting information to PayPal to defend themselves only when the `dispute_life_cycle_stage` is `CHARGEBACK`, `PRE_ARBITRATION`, or `ARBITRATION`. They can provide a note that describes their part with details or upload any supporting documents to support their side. For constraints and rules regarding documents, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#documents">documents</a>.<br/>To make this request, specify the dispute ID in the URI and specify the notes in the JSON request body. This method differs from the provide evidence method which supports only multipart request, where PayPal asks the concerned party for evidence.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        supporting_document : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsequentAction
            A successful request returns the HTTP `200 OK` status code and a JSON response body that includes a link to the dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes_actions.disputes_provide_supporting_info(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disputes_provide_supporting_info(
            id, supporting_document=supporting_document, request_options=request_options
        )
        return _response.data
