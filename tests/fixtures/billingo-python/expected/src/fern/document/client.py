

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.currency import Currency
from ..types.discount import Discount
from ..types.document import Document
from ..types.document_format import DocumentFormat
from ..types.document_insert_items_item import DocumentInsertItemsItem
from ..types.document_insert_type import DocumentInsertType
from ..types.document_language import DocumentLanguage
from ..types.document_list import DocumentList
from ..types.document_public_url import DocumentPublicUrl
from ..types.document_settings import DocumentSettings
from ..types.document_type import DocumentType
from ..types.online_szamla_status import OnlineSzamlaStatus
from ..types.payment_history import PaymentHistory
from ..types.payment_method import PaymentMethod
from ..types.payment_status import PaymentStatus
from ..types.receipt_insert_items_item import ReceiptInsertItemsItem
from ..types.send_document import SendDocument
from .raw_client import AsyncRawDocumentClient, RawDocumentClient
from .types.modification_document_insert_items_item import ModificationDocumentInsertItemsItem


OMIT = typing.cast(typing.Any, ...)


class DocumentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDocumentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDocumentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDocumentClient
        """
        return self._raw_client

    def list_document(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        block_id: typing.Optional[int] = None,
        partner_id: typing.Optional[int] = None,
        payment_method: typing.Optional[PaymentMethod] = None,
        payment_status: typing.Optional[PaymentStatus] = None,
        start_date: typing.Optional[dt.date] = None,
        end_date: typing.Optional[dt.date] = None,
        start_number: typing.Optional[int] = None,
        end_number: typing.Optional[int] = None,
        start_year: typing.Optional[int] = None,
        end_year: typing.Optional[int] = None,
        type: typing.Optional[DocumentType] = None,
        query: typing.Optional[str] = None,
        paid_start_date: typing.Optional[dt.date] = None,
        paid_end_date: typing.Optional[dt.date] = None,
        fulfillment_start_date: typing.Optional[dt.date] = None,
        fulfillment_end_date: typing.Optional[dt.date] = None,
        last_modified_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentList:
        """
        Returns a list of your documents. The documents are returned sorted by creation date, with the most recent documents appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        block_id : typing.Optional[int]
            Filter documents by the identifier of your DocumentBlock.

        partner_id : typing.Optional[int]
            Filter documents by the identifier of your Partner.

        payment_method : typing.Optional[PaymentMethod]
            Filter documents by PaymentMethod value.

        payment_status : typing.Optional[PaymentStatus]
            Filter documents by PaymentStatus value.

        start_date : typing.Optional[dt.date]
            Filter documents by their invoice date.

        end_date : typing.Optional[dt.date]
            Filter documents by their invoice date.

        start_number : typing.Optional[int]
            Starting number of the document, should not contain year or any other formatting. Required if `start_year` given

        end_number : typing.Optional[int]
            Ending number of the document, should not contain year or any other formatting. Required if `end_year` given

        start_year : typing.Optional[int]
            Year for `start_number` parameter. Required if `start_number` given.

        end_year : typing.Optional[int]
            Year for `end_number` parameter. Required if `end_number` given.

        type : typing.Optional[DocumentType]
            Filter documents by type

        query : typing.Optional[str]
            Filter documents by the given text

        paid_start_date : typing.Optional[dt.date]
            Filter documents by their payment date.

        paid_end_date : typing.Optional[dt.date]
            Filter documents by their payment date.

        fulfillment_start_date : typing.Optional[dt.date]
            Filter documents by their fulfillment date.

        fulfillment_end_date : typing.Optional[dt.date]
            Filter documents by their fulfillment date.

        last_modified_date : typing.Optional[str]
            Filter documents by their last modified date.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentList
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.list_document()
        """
        _response = self._raw_client.list_document(
            page=page,
            per_page=per_page,
            block_id=block_id,
            partner_id=partner_id,
            payment_method=payment_method,
            payment_status=payment_status,
            start_date=start_date,
            end_date=end_date,
            start_number=start_number,
            end_number=end_number,
            start_year=start_year,
            end_year=end_year,
            type=type,
            query=query,
            paid_start_date=paid_start_date,
            paid_end_date=paid_end_date,
            fulfillment_start_date=fulfillment_start_date,
            fulfillment_end_date=fulfillment_end_date,
            last_modified_date=last_modified_date,
            request_options=request_options,
        )
        return _response.data

    def create_document(
        self,
        *,
        partner_id: int,
        block_id: int,
        type: DocumentInsertType,
        fulfillment_date: dt.date,
        due_date: dt.date,
        payment_method: PaymentMethod,
        language: DocumentLanguage,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        bank_account_id: typing.Optional[int] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        paid: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[DocumentInsertItemsItem]] = OMIT,
        comment: typing.Optional[str] = OMIT,
        settings: typing.Optional[DocumentSettings] = OMIT,
        advance_invoice: typing.Optional[typing.Sequence[int]] = OMIT,
        discount: typing.Optional[Discount] = OMIT,
        instant_payment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a new document. Returns a document object if the create is succeded.

        Parameters
        ----------
        partner_id : int

        block_id : int

        type : DocumentInsertType

        fulfillment_date : dt.date

        due_date : dt.date

        payment_method : PaymentMethod

        language : DocumentLanguage

        currency : Currency

        vendor_id : typing.Optional[str]

        bank_account_id : typing.Optional[int]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        paid : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[DocumentInsertItemsItem]]

        comment : typing.Optional[str]

        settings : typing.Optional[DocumentSettings]

        advance_invoice : typing.Optional[typing.Sequence[int]]

        discount : typing.Optional[Discount]

        instant_payment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document created successfully.

        Examples
        --------
        import datetime

        from fern import (
            Currency,
            DocumentInsertType,
            DocumentLanguage,
            FernApi,
            PaymentMethod,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.create_document(
            partner_id=1,
            block_id=1,
            type=DocumentInsertType.ADVANCE,
            fulfillment_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            due_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            payment_method=PaymentMethod.ARUHITEL,
            language=DocumentLanguage.DE,
            currency=Currency.AED,
        )
        """
        _response = self._raw_client.create_document(
            partner_id=partner_id,
            block_id=block_id,
            type=type,
            fulfillment_date=fulfillment_date,
            due_date=due_date,
            payment_method=payment_method,
            language=language,
            currency=currency,
            vendor_id=vendor_id,
            bank_account_id=bank_account_id,
            conversion_rate=conversion_rate,
            electronic=electronic,
            paid=paid,
            items=items,
            comment=comment,
            settings=settings,
            advance_invoice=advance_invoice,
            discount=discount,
            instant_payment=instant_payment,
            request_options=request_options,
        )
        return _response.data

    def create_receipt(
        self,
        *,
        block_id: int,
        type: DocumentType,
        payment_method: PaymentMethod,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[ReceiptInsertItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a new receipt. Returns a document object if the create is succeded.

        Parameters
        ----------
        block_id : int

        type : DocumentType

        payment_method : PaymentMethod

        currency : Currency

        vendor_id : typing.Optional[str]

        partner_id : typing.Optional[int]

        name : typing.Optional[str]

        emails : typing.Optional[typing.Sequence[str]]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[ReceiptInsertItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Receipt created successfully.

        Examples
        --------
        from fern import Currency, DocumentType, FernApi, PaymentMethod

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.create_receipt(
            block_id=1,
            type=DocumentType.ADVANCE,
            payment_method=PaymentMethod.ARUHITEL,
            currency=Currency.AED,
        )
        """
        _response = self._raw_client.create_receipt(
            block_id=block_id,
            type=type,
            payment_method=payment_method,
            currency=currency,
            vendor_id=vendor_id,
            partner_id=partner_id,
            name=name,
            emails=emails,
            conversion_rate=conversion_rate,
            electronic=electronic,
            items=items,
            request_options=request_options,
        )
        return _response.data

    def create_receipt_from_draft(
        self,
        id: int,
        *,
        block_id: int,
        type: DocumentType,
        payment_method: PaymentMethod,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[ReceiptInsertItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Converts a draft to a receipt. Returns the receipt object if the convert is succeded.

        Parameters
        ----------
        id : int

        block_id : int

        type : DocumentType

        payment_method : PaymentMethod

        currency : Currency

        vendor_id : typing.Optional[str]

        partner_id : typing.Optional[int]

        name : typing.Optional[str]

        emails : typing.Optional[typing.Sequence[str]]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[ReceiptInsertItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Draft converted successfully.

        Examples
        --------
        from fern import Currency, DocumentType, FernApi, PaymentMethod

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.create_receipt_from_draft(
            id=1,
            block_id=1,
            type=DocumentType.ADVANCE,
            payment_method=PaymentMethod.ARUHITEL,
            currency=Currency.AED,
        )
        """
        _response = self._raw_client.create_receipt_from_draft(
            id,
            block_id=block_id,
            type=type,
            payment_method=payment_method,
            currency=currency,
            vendor_id=vendor_id,
            partner_id=partner_id,
            name=name,
            emails=emails,
            conversion_rate=conversion_rate,
            electronic=electronic,
            items=items,
            request_options=request_options,
        )
        return _response.data

    def get_document_by_vendor_id(
        self, vendor_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Document:
        """
        Retrieves the details of an existing document by vendor id.

        Parameters
        ----------
        vendor_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.get_document_by_vendor_id(
            vendor_id="vendor_id",
        )
        """
        _response = self._raw_client.get_document_by_vendor_id(vendor_id, request_options=request_options)
        return _response.data

    def get_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Document:
        """
        Retrieves the details of an existing document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.get_document(
            id=1,
        )
        """
        _response = self._raw_client.get_document(id, request_options=request_options)
        return _response.data

    def create_document_from_draft(
        self,
        id: int,
        *,
        partner_id: int,
        block_id: int,
        type: DocumentInsertType,
        fulfillment_date: dt.date,
        due_date: dt.date,
        payment_method: PaymentMethod,
        language: DocumentLanguage,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        bank_account_id: typing.Optional[int] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        paid: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[DocumentInsertItemsItem]] = OMIT,
        comment: typing.Optional[str] = OMIT,
        settings: typing.Optional[DocumentSettings] = OMIT,
        advance_invoice: typing.Optional[typing.Sequence[int]] = OMIT,
        discount: typing.Optional[Discount] = OMIT,
        instant_payment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Converts a draft to an invoice. Returns the invoice object if the convert is succeded.

        Parameters
        ----------
        id : int

        partner_id : int

        block_id : int

        type : DocumentInsertType

        fulfillment_date : dt.date

        due_date : dt.date

        payment_method : PaymentMethod

        language : DocumentLanguage

        currency : Currency

        vendor_id : typing.Optional[str]

        bank_account_id : typing.Optional[int]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        paid : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[DocumentInsertItemsItem]]

        comment : typing.Optional[str]

        settings : typing.Optional[DocumentSettings]

        advance_invoice : typing.Optional[typing.Sequence[int]]

        discount : typing.Optional[Discount]

        instant_payment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Draft converted successfully.

        Examples
        --------
        import datetime

        from fern import (
            Currency,
            DocumentInsertType,
            DocumentLanguage,
            FernApi,
            PaymentMethod,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.create_document_from_draft(
            id=1,
            partner_id=1,
            block_id=1,
            type=DocumentInsertType.ADVANCE,
            fulfillment_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            due_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            payment_method=PaymentMethod.ARUHITEL,
            language=DocumentLanguage.DE,
            currency=Currency.AED,
        )
        """
        _response = self._raw_client.create_document_from_draft(
            id,
            partner_id=partner_id,
            block_id=block_id,
            type=type,
            fulfillment_date=fulfillment_date,
            due_date=due_date,
            payment_method=payment_method,
            language=language,
            currency=currency,
            vendor_id=vendor_id,
            bank_account_id=bank_account_id,
            conversion_rate=conversion_rate,
            electronic=electronic,
            paid=paid,
            items=items,
            comment=comment,
            settings=settings,
            advance_invoice=advance_invoice,
            discount=discount,
            instant_payment=instant_payment,
            request_options=request_options,
        )
        return _response.data

    def delete_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing draft.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.delete_document(
            id=1,
        )
        """
        _response = self._raw_client.delete_document(id, request_options=request_options)
        return _response.data

    def archive_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive an existing proforma document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.archive_document(
            id=1,
        )
        """
        _response = self._raw_client.archive_document(id, request_options=request_options)
        return _response.data

    def cancel_document(
        self,
        id: int,
        *,
        cancellation_reason: typing.Optional[str] = OMIT,
        cancellation_recipients: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Cancel a document. Returns a cancellation document object if the cancellation is succeded.

        Parameters
        ----------
        id : int

        cancellation_reason : typing.Optional[str]

        cancellation_recipients : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document cancellation successfully. Cancel document returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.cancel_document(
            id=1,
        )
        """
        _response = self._raw_client.cancel_document(
            id,
            cancellation_reason=cancellation_reason,
            cancellation_recipients=cancellation_recipients,
            request_options=request_options,
        )
        return _response.data

    def document_copy(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Document:
        """
        Copy a document. Returns the new document if the copy was succeded.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document copied successfully. The created document returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.document_copy(
            id=1,
        )
        """
        _response = self._raw_client.document_copy(id, request_options=request_options)
        return _response.data

    def create_document_from_proforma(
        self,
        id: int,
        *,
        document_type: typing.Optional[DocumentType] = OMIT,
        fulfillment_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        document_format: typing.Optional[DocumentFormat] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a new document from proforma. Returns a document object if the create is succeded.

        Parameters
        ----------
        id : int

        document_type : typing.Optional[DocumentType]

        fulfillment_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        document_format : typing.Optional[DocumentFormat]

        comment : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.create_document_from_proforma(
            id=1,
        )
        """
        _response = self._raw_client.create_document_from_proforma(
            id,
            document_type=document_type,
            fulfillment_date=fulfillment_date,
            due_date=due_date,
            document_format=document_format,
            comment=comment,
            request_options=request_options,
        )
        return _response.data

    def create_modification_document(
        self,
        id: int,
        *,
        due_date: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        without_financial_fulfillment: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[ModificationDocumentInsertItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a modification document for the given document. Returns a new document object if the create is successful.

        Parameters
        ----------
        id : int

        due_date : typing.Optional[dt.date]

        comment : typing.Optional[str]

        payment_method : typing.Optional[PaymentMethod]

        without_financial_fulfillment : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[ModificationDocumentInsertItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Modification document created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.create_modification_document(
            id=1,
        )
        """
        _response = self._raw_client.create_modification_document(
            id,
            due_date=due_date,
            comment=comment,
            payment_method=payment_method,
            without_financial_fulfillment=without_financial_fulfillment,
            items=items,
            request_options=request_options,
        )
        return _response.data

    def download_document(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Download a document. Returns a document in PDF format.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Document PDF file.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.download_document(
            id=1,
        )
        """
        with self._raw_client.download_document(id, request_options=request_options) as r:
            yield from r.data

    def get_online_szamla_status(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnlineSzamlaStatus:
        """
        Retrieves the details of an existing document status.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnlineSzamlaStatus
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.get_online_szamla_status(
            id=1,
        )
        """
        _response = self._raw_client.get_online_szamla_status(id, request_options=request_options)
        return _response.data

    def get_payment(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PaymentHistory]:
        """
        Retrieves the details of payment history an existing document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaymentHistory]
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.get_payment(
            id=1,
        )
        """
        _response = self._raw_client.get_payment(id, request_options=request_options)
        return _response.data

    def update_payment(
        self,
        id: int,
        *,
        request: typing.Sequence[PaymentHistory],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PaymentHistory]:
        """
        Update payment history an existing document. Returns a payment history object if the update is succeded.

        Parameters
        ----------
        id : int

        request : typing.Sequence[PaymentHistory]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaymentHistory]
            Payment history updated successfully.

        Examples
        --------
        import datetime

        from fern import FernApi, PaymentHistory, PaymentMethod

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.update_payment(
            id=1,
            request=[
                PaymentHistory(
                    date=datetime.date.fromisoformat(
                        "2023-01-15",
                    ),
                    price=1.1,
                    payment_method=PaymentMethod.ARUHITEL,
                )
            ],
        )
        """
        _response = self._raw_client.update_payment(id, request=request, request_options=request_options)
        return _response.data

    def delete_payment(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PaymentHistory]:
        """
        Delete all exist payment history on document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaymentHistory]
            Payment history deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.delete_payment(
            id=1,
        )
        """
        _response = self._raw_client.delete_payment(id, request_options=request_options)
        return _response.data

    def pos_print(
        self, id: int, *, size: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Returns a printable POS PDF file of a particular document.

        Parameters
        ----------
        id : int

        size : float
            In which size the POS PDF should be rendered.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            A printable PDF document

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.pos_print(
            id=1,
            size=1.1,
        )
        """
        with self._raw_client.pos_print(id, size=size, request_options=request_options) as r:
            yield from r.data

    def get_public_url(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> DocumentPublicUrl:
        """
        Retrieves public url to download an existing document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentPublicUrl
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.get_public_url(
            id=1,
        )
        """
        _response = self._raw_client.get_public_url(id, request_options=request_options)
        return _response.data

    def send_document(
        self,
        id: int,
        *,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SendDocument:
        """
        Returns a list of emails, where the invoice is sent.

        Parameters
        ----------
        id : int

        emails : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendDocument
            List of email adresses where the invoice sent.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document.send_document(
            id=1,
        )
        """
        _response = self._raw_client.send_document(id, emails=emails, request_options=request_options)
        return _response.data


class AsyncDocumentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDocumentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDocumentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDocumentClient
        """
        return self._raw_client

    async def list_document(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        block_id: typing.Optional[int] = None,
        partner_id: typing.Optional[int] = None,
        payment_method: typing.Optional[PaymentMethod] = None,
        payment_status: typing.Optional[PaymentStatus] = None,
        start_date: typing.Optional[dt.date] = None,
        end_date: typing.Optional[dt.date] = None,
        start_number: typing.Optional[int] = None,
        end_number: typing.Optional[int] = None,
        start_year: typing.Optional[int] = None,
        end_year: typing.Optional[int] = None,
        type: typing.Optional[DocumentType] = None,
        query: typing.Optional[str] = None,
        paid_start_date: typing.Optional[dt.date] = None,
        paid_end_date: typing.Optional[dt.date] = None,
        fulfillment_start_date: typing.Optional[dt.date] = None,
        fulfillment_end_date: typing.Optional[dt.date] = None,
        last_modified_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentList:
        """
        Returns a list of your documents. The documents are returned sorted by creation date, with the most recent documents appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        block_id : typing.Optional[int]
            Filter documents by the identifier of your DocumentBlock.

        partner_id : typing.Optional[int]
            Filter documents by the identifier of your Partner.

        payment_method : typing.Optional[PaymentMethod]
            Filter documents by PaymentMethod value.

        payment_status : typing.Optional[PaymentStatus]
            Filter documents by PaymentStatus value.

        start_date : typing.Optional[dt.date]
            Filter documents by their invoice date.

        end_date : typing.Optional[dt.date]
            Filter documents by their invoice date.

        start_number : typing.Optional[int]
            Starting number of the document, should not contain year or any other formatting. Required if `start_year` given

        end_number : typing.Optional[int]
            Ending number of the document, should not contain year or any other formatting. Required if `end_year` given

        start_year : typing.Optional[int]
            Year for `start_number` parameter. Required if `start_number` given.

        end_year : typing.Optional[int]
            Year for `end_number` parameter. Required if `end_number` given.

        type : typing.Optional[DocumentType]
            Filter documents by type

        query : typing.Optional[str]
            Filter documents by the given text

        paid_start_date : typing.Optional[dt.date]
            Filter documents by their payment date.

        paid_end_date : typing.Optional[dt.date]
            Filter documents by their payment date.

        fulfillment_start_date : typing.Optional[dt.date]
            Filter documents by their fulfillment date.

        fulfillment_end_date : typing.Optional[dt.date]
            Filter documents by their fulfillment date.

        last_modified_date : typing.Optional[str]
            Filter documents by their last modified date.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentList
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.list_document()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_document(
            page=page,
            per_page=per_page,
            block_id=block_id,
            partner_id=partner_id,
            payment_method=payment_method,
            payment_status=payment_status,
            start_date=start_date,
            end_date=end_date,
            start_number=start_number,
            end_number=end_number,
            start_year=start_year,
            end_year=end_year,
            type=type,
            query=query,
            paid_start_date=paid_start_date,
            paid_end_date=paid_end_date,
            fulfillment_start_date=fulfillment_start_date,
            fulfillment_end_date=fulfillment_end_date,
            last_modified_date=last_modified_date,
            request_options=request_options,
        )
        return _response.data

    async def create_document(
        self,
        *,
        partner_id: int,
        block_id: int,
        type: DocumentInsertType,
        fulfillment_date: dt.date,
        due_date: dt.date,
        payment_method: PaymentMethod,
        language: DocumentLanguage,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        bank_account_id: typing.Optional[int] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        paid: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[DocumentInsertItemsItem]] = OMIT,
        comment: typing.Optional[str] = OMIT,
        settings: typing.Optional[DocumentSettings] = OMIT,
        advance_invoice: typing.Optional[typing.Sequence[int]] = OMIT,
        discount: typing.Optional[Discount] = OMIT,
        instant_payment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a new document. Returns a document object if the create is succeded.

        Parameters
        ----------
        partner_id : int

        block_id : int

        type : DocumentInsertType

        fulfillment_date : dt.date

        due_date : dt.date

        payment_method : PaymentMethod

        language : DocumentLanguage

        currency : Currency

        vendor_id : typing.Optional[str]

        bank_account_id : typing.Optional[int]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        paid : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[DocumentInsertItemsItem]]

        comment : typing.Optional[str]

        settings : typing.Optional[DocumentSettings]

        advance_invoice : typing.Optional[typing.Sequence[int]]

        discount : typing.Optional[Discount]

        instant_payment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document created successfully.

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            Currency,
            DocumentInsertType,
            DocumentLanguage,
            PaymentMethod,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.create_document(
                partner_id=1,
                block_id=1,
                type=DocumentInsertType.ADVANCE,
                fulfillment_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                due_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                payment_method=PaymentMethod.ARUHITEL,
                language=DocumentLanguage.DE,
                currency=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_document(
            partner_id=partner_id,
            block_id=block_id,
            type=type,
            fulfillment_date=fulfillment_date,
            due_date=due_date,
            payment_method=payment_method,
            language=language,
            currency=currency,
            vendor_id=vendor_id,
            bank_account_id=bank_account_id,
            conversion_rate=conversion_rate,
            electronic=electronic,
            paid=paid,
            items=items,
            comment=comment,
            settings=settings,
            advance_invoice=advance_invoice,
            discount=discount,
            instant_payment=instant_payment,
            request_options=request_options,
        )
        return _response.data

    async def create_receipt(
        self,
        *,
        block_id: int,
        type: DocumentType,
        payment_method: PaymentMethod,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[ReceiptInsertItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a new receipt. Returns a document object if the create is succeded.

        Parameters
        ----------
        block_id : int

        type : DocumentType

        payment_method : PaymentMethod

        currency : Currency

        vendor_id : typing.Optional[str]

        partner_id : typing.Optional[int]

        name : typing.Optional[str]

        emails : typing.Optional[typing.Sequence[str]]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[ReceiptInsertItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Receipt created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency, DocumentType, PaymentMethod

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.create_receipt(
                block_id=1,
                type=DocumentType.ADVANCE,
                payment_method=PaymentMethod.ARUHITEL,
                currency=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_receipt(
            block_id=block_id,
            type=type,
            payment_method=payment_method,
            currency=currency,
            vendor_id=vendor_id,
            partner_id=partner_id,
            name=name,
            emails=emails,
            conversion_rate=conversion_rate,
            electronic=electronic,
            items=items,
            request_options=request_options,
        )
        return _response.data

    async def create_receipt_from_draft(
        self,
        id: int,
        *,
        block_id: int,
        type: DocumentType,
        payment_method: PaymentMethod,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[ReceiptInsertItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Converts a draft to a receipt. Returns the receipt object if the convert is succeded.

        Parameters
        ----------
        id : int

        block_id : int

        type : DocumentType

        payment_method : PaymentMethod

        currency : Currency

        vendor_id : typing.Optional[str]

        partner_id : typing.Optional[int]

        name : typing.Optional[str]

        emails : typing.Optional[typing.Sequence[str]]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[ReceiptInsertItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Draft converted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency, DocumentType, PaymentMethod

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.create_receipt_from_draft(
                id=1,
                block_id=1,
                type=DocumentType.ADVANCE,
                payment_method=PaymentMethod.ARUHITEL,
                currency=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_receipt_from_draft(
            id,
            block_id=block_id,
            type=type,
            payment_method=payment_method,
            currency=currency,
            vendor_id=vendor_id,
            partner_id=partner_id,
            name=name,
            emails=emails,
            conversion_rate=conversion_rate,
            electronic=electronic,
            items=items,
            request_options=request_options,
        )
        return _response.data

    async def get_document_by_vendor_id(
        self, vendor_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Document:
        """
        Retrieves the details of an existing document by vendor id.

        Parameters
        ----------
        vendor_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.get_document_by_vendor_id(
                vendor_id="vendor_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_document_by_vendor_id(vendor_id, request_options=request_options)
        return _response.data

    async def get_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Document:
        """
        Retrieves the details of an existing document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.get_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_document(id, request_options=request_options)
        return _response.data

    async def create_document_from_draft(
        self,
        id: int,
        *,
        partner_id: int,
        block_id: int,
        type: DocumentInsertType,
        fulfillment_date: dt.date,
        due_date: dt.date,
        payment_method: PaymentMethod,
        language: DocumentLanguage,
        currency: Currency,
        vendor_id: typing.Optional[str] = OMIT,
        bank_account_id: typing.Optional[int] = OMIT,
        conversion_rate: typing.Optional[float] = OMIT,
        electronic: typing.Optional[bool] = OMIT,
        paid: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[DocumentInsertItemsItem]] = OMIT,
        comment: typing.Optional[str] = OMIT,
        settings: typing.Optional[DocumentSettings] = OMIT,
        advance_invoice: typing.Optional[typing.Sequence[int]] = OMIT,
        discount: typing.Optional[Discount] = OMIT,
        instant_payment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Converts a draft to an invoice. Returns the invoice object if the convert is succeded.

        Parameters
        ----------
        id : int

        partner_id : int

        block_id : int

        type : DocumentInsertType

        fulfillment_date : dt.date

        due_date : dt.date

        payment_method : PaymentMethod

        language : DocumentLanguage

        currency : Currency

        vendor_id : typing.Optional[str]

        bank_account_id : typing.Optional[int]

        conversion_rate : typing.Optional[float]

        electronic : typing.Optional[bool]

        paid : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[DocumentInsertItemsItem]]

        comment : typing.Optional[str]

        settings : typing.Optional[DocumentSettings]

        advance_invoice : typing.Optional[typing.Sequence[int]]

        discount : typing.Optional[Discount]

        instant_payment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Draft converted successfully.

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            Currency,
            DocumentInsertType,
            DocumentLanguage,
            PaymentMethod,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.create_document_from_draft(
                id=1,
                partner_id=1,
                block_id=1,
                type=DocumentInsertType.ADVANCE,
                fulfillment_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                due_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                payment_method=PaymentMethod.ARUHITEL,
                language=DocumentLanguage.DE,
                currency=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_document_from_draft(
            id,
            partner_id=partner_id,
            block_id=block_id,
            type=type,
            fulfillment_date=fulfillment_date,
            due_date=due_date,
            payment_method=payment_method,
            language=language,
            currency=currency,
            vendor_id=vendor_id,
            bank_account_id=bank_account_id,
            conversion_rate=conversion_rate,
            electronic=electronic,
            paid=paid,
            items=items,
            comment=comment,
            settings=settings,
            advance_invoice=advance_invoice,
            discount=discount,
            instant_payment=instant_payment,
            request_options=request_options,
        )
        return _response.data

    async def delete_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing draft.

        Parameters
        ----------
        id : int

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.delete_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_document(id, request_options=request_options)
        return _response.data

    async def archive_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive an existing proforma document.

        Parameters
        ----------
        id : int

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.archive_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_document(id, request_options=request_options)
        return _response.data

    async def cancel_document(
        self,
        id: int,
        *,
        cancellation_reason: typing.Optional[str] = OMIT,
        cancellation_recipients: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Cancel a document. Returns a cancellation document object if the cancellation is succeded.

        Parameters
        ----------
        id : int

        cancellation_reason : typing.Optional[str]

        cancellation_recipients : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document cancellation successfully. Cancel document returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.cancel_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_document(
            id,
            cancellation_reason=cancellation_reason,
            cancellation_recipients=cancellation_recipients,
            request_options=request_options,
        )
        return _response.data

    async def document_copy(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Document:
        """
        Copy a document. Returns the new document if the copy was succeded.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document copied successfully. The created document returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.document_copy(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.document_copy(id, request_options=request_options)
        return _response.data

    async def create_document_from_proforma(
        self,
        id: int,
        *,
        document_type: typing.Optional[DocumentType] = OMIT,
        fulfillment_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        document_format: typing.Optional[DocumentFormat] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a new document from proforma. Returns a document object if the create is succeded.

        Parameters
        ----------
        id : int

        document_type : typing.Optional[DocumentType]

        fulfillment_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        document_format : typing.Optional[DocumentFormat]

        comment : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Document created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.create_document_from_proforma(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_document_from_proforma(
            id,
            document_type=document_type,
            fulfillment_date=fulfillment_date,
            due_date=due_date,
            document_format=document_format,
            comment=comment,
            request_options=request_options,
        )
        return _response.data

    async def create_modification_document(
        self,
        id: int,
        *,
        due_date: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        without_financial_fulfillment: typing.Optional[bool] = OMIT,
        items: typing.Optional[typing.Sequence[ModificationDocumentInsertItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a modification document for the given document. Returns a new document object if the create is successful.

        Parameters
        ----------
        id : int

        due_date : typing.Optional[dt.date]

        comment : typing.Optional[str]

        payment_method : typing.Optional[PaymentMethod]

        without_financial_fulfillment : typing.Optional[bool]

        items : typing.Optional[typing.Sequence[ModificationDocumentInsertItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Modification document created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.create_modification_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_modification_document(
            id,
            due_date=due_date,
            comment=comment,
            payment_method=payment_method,
            without_financial_fulfillment=without_financial_fulfillment,
            items=items,
            request_options=request_options,
        )
        return _response.data

    async def download_document(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Download a document. Returns a document in PDF format.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Document PDF file.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.download_document(
                id=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_document(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_online_szamla_status(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnlineSzamlaStatus:
        """
        Retrieves the details of an existing document status.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnlineSzamlaStatus
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.get_online_szamla_status(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_online_szamla_status(id, request_options=request_options)
        return _response.data

    async def get_payment(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PaymentHistory]:
        """
        Retrieves the details of payment history an existing document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaymentHistory]
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.get_payment(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payment(id, request_options=request_options)
        return _response.data

    async def update_payment(
        self,
        id: int,
        *,
        request: typing.Sequence[PaymentHistory],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PaymentHistory]:
        """
        Update payment history an existing document. Returns a payment history object if the update is succeded.

        Parameters
        ----------
        id : int

        request : typing.Sequence[PaymentHistory]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaymentHistory]
            Payment history updated successfully.

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, PaymentHistory, PaymentMethod

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.update_payment(
                id=1,
                request=[
                    PaymentHistory(
                        date=datetime.date.fromisoformat(
                            "2023-01-15",
                        ),
                        price=1.1,
                        payment_method=PaymentMethod.ARUHITEL,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_payment(id, request=request, request_options=request_options)
        return _response.data

    async def delete_payment(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PaymentHistory]:
        """
        Delete all exist payment history on document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaymentHistory]
            Payment history deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.delete_payment(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payment(id, request_options=request_options)
        return _response.data

    async def pos_print(
        self, id: int, *, size: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns a printable POS PDF file of a particular document.

        Parameters
        ----------
        id : int

        size : float
            In which size the POS PDF should be rendered.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            A printable PDF document

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.pos_print(
                id=1,
                size=1.1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.pos_print(id, size=size, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_public_url(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DocumentPublicUrl:
        """
        Retrieves public url to download an existing document.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentPublicUrl
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.get_public_url(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_url(id, request_options=request_options)
        return _response.data

    async def send_document(
        self,
        id: int,
        *,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SendDocument:
        """
        Returns a list of emails, where the invoice is sent.

        Parameters
        ----------
        id : int

        emails : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendDocument
            List of email adresses where the invoice sent.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document.send_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_document(id, emails=emails, request_options=request_options)
        return _response.data
