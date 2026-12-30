

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.expense import Expense
from ..types.expense_status import ExpenseStatus
from .raw_client import AsyncRawExpensesClient, RawExpensesClient
from .types.get_expense_categories_response import GetExpenseCategoriesResponse
from .types.get_expense_payment_methods_response import GetExpensePaymentMethodsResponse
from .types.get_expenses_response import GetExpensesResponse
from .types.post_expenses_file_upload_response import PostExpensesFileUploadResponse


OMIT = typing.cast(typing.Any, ...)


class ExpensesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExpensesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExpensesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExpensesClient
        """
        return self._raw_client

    def get_user_expenses(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetExpensesResponse:
        """
        Retrieves the current user's expense requests (up to 100 most recent).
        Results include category, payment method, and currency details.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExpensesResponse
            List of user expenses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.expenses.get_user_expenses()
        """
        _response = self._raw_client.get_user_expenses(request_options=request_options)
        return _response.data

    def add_expense_with_optional_receipt_upload(
        self,
        *,
        payment_method: int,
        payee: str,
        category: int,
        id: typing.Optional[int] = OMIT,
        expense_date: typing.Optional[dt.date] = OMIT,
        transaction_no: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        currency: typing.Optional[int] = OMIT,
        amount: typing.Optional[float] = OMIT,
        receipt: typing.Optional[str] = OMIT,
        receipt_filename: typing.Optional[str] = OMIT,
        receipt2: typing.Optional[str] = OMIT,
        receipt2filename: typing.Optional[str] = OMIT,
        receipt3: typing.Optional[str] = OMIT,
        receipt3filename: typing.Optional[str] = OMIT,
        attachment1: typing.Optional[str] = OMIT,
        attachment2: typing.Optional[str] = OMIT,
        attachment3: typing.Optional[str] = OMIT,
        status: typing.Optional[ExpenseStatus] = OMIT,
        category_name: typing.Optional[str] = OMIT,
        payment_method_name: typing.Optional[str] = OMIT,
        currency_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Expense:
        """
        Create a new expense request with optional receipt image upload.

        **Receipt Upload for Mobile Apps (Flutter, React Native, etc.)**:
        You can include receipt images captured via camera directly in the JSON payload
        using base64 encoding. This eliminates the need for a separate file upload step.

        **Supported formats**: jpg, jpeg, png, gif, bmp, webp, heic, heif
        **Maximum file size**: 10MB per image
        **Maximum attachments**: 3 receipts per expense

        **Base64 Format Options**:
        - With data URI: `"data:image/jpeg;base64,/9j/4AAQ..."`
        - Raw base64: `"/9j/4AAQSkZJRg..."`

        **Alternative: Separate File Upload**:
        You can also upload files separately using `/expenses/file-upload`
        and reference the returned filename in `attachment1`, `attachment2`, or `attachment3`.

        Parameters
        ----------
        payment_method : int
            Payment method ID (from /expense/payment-methods)

        payee : str
            Vendor/payee name

        category : int
            Expense category ID (from /expense/categories)

        id : typing.Optional[int]

        expense_date : typing.Optional[dt.date]
            Date of the expense

        transaction_no : typing.Optional[str]
            Transaction reference number

        notes : typing.Optional[str]
            Additional notes about the expense

        currency : typing.Optional[int]
            Currency ID

        amount : typing.Optional[float]
            Expense amount

        receipt : typing.Optional[str]
            Base64-encoded receipt image (primary attachment).
            Accepts data URI format (data:image/jpeg;base64,...) or raw base64 string.
            Ideal for camera-captured images from mobile apps (Flutter, React Native).

        receipt_filename : typing.Optional[str]
            Optional original filename for the receipt

        receipt2 : typing.Optional[str]
            Base64-encoded second receipt image (optional)

        receipt2filename : typing.Optional[str]
            Optional filename for second receipt

        receipt3 : typing.Optional[str]
            Base64-encoded third receipt image (optional)

        receipt3filename : typing.Optional[str]
            Optional filename for third receipt

        attachment1 : typing.Optional[str]
            Saved filename of first attachment (returned after save)

        attachment2 : typing.Optional[str]
            Saved filename of second attachment

        attachment3 : typing.Optional[str]
            Saved filename of third attachment

        status : typing.Optional[ExpenseStatus]
            Approval status of the expense

        category_name : typing.Optional[str]
            Category name (populated in responses)

        payment_method_name : typing.Optional[str]
            Payment method name (populated in responses)

        currency_name : typing.Optional[str]
            Currency code (populated in responses)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Expense
            Expense created successfully

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.expenses.add_expense_with_optional_receipt_upload(
            expense_date=datetime.date.fromisoformat(
                "2026-04-06",
            ),
            payment_method=1,
            payee="Office Supplies Inc",
            category=1,
            notes="Office supplies for Q2",
            currency=1,
            amount=125.5,
            receipt="data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD...",
        )
        """
        _response = self._raw_client.add_expense_with_optional_receipt_upload(
            payment_method=payment_method,
            payee=payee,
            category=category,
            id=id,
            expense_date=expense_date,
            transaction_no=transaction_no,
            notes=notes,
            currency=currency,
            amount=amount,
            receipt=receipt,
            receipt_filename=receipt_filename,
            receipt2=receipt2,
            receipt2filename=receipt2filename,
            receipt3=receipt3,
            receipt3filename=receipt3filename,
            attachment1=attachment1,
            attachment2=attachment2,
            attachment3=attachment3,
            status=status,
            category_name=category_name,
            payment_method_name=payment_method_name,
            currency_name=currency_name,
            request_options=request_options,
        )
        return _response.data

    def get_expense_categories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExpenseCategoriesResponse:
        """
        Retrieves all available expense categories.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExpenseCategoriesResponse
            List of expense categories

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.expenses.get_expense_categories()
        """
        _response = self._raw_client.get_expense_categories(request_options=request_options)
        return _response.data

    def get_payment_methods(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExpensePaymentMethodsResponse:
        """
        Retrieves all available payment methods.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExpensePaymentMethodsResponse
            List of payment methods

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.expenses.get_payment_methods()
        """
        _response = self._raw_client.get_payment_methods(request_options=request_options)
        return _response.data

    def upload_expense_attachment_multipart(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PostExpensesFileUploadResponse:
        """
        Upload an expense attachment using multipart form data.
        This is an alternative to base64 encoding in the expense submission.

        After uploading, use the returned filename in `attachment1`, `attachment2`,
        or `attachment3` fields when creating an expense.

        **Note**: For mobile apps, consider using the base64 `receipt` field
        in POST /expense instead for a simpler single-request workflow.

        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExpensesFileUploadResponse
            File uploaded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.expenses.upload_expense_attachment_multipart()
        """
        _response = self._raw_client.upload_expense_attachment_multipart(file=file, request_options=request_options)
        return _response.data

    def list_all_expense_claims_admin(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Admin/manager — lists all expense claims for review/approval.

        Parameters
        ----------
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
        )
        client.expenses.list_all_expense_claims_admin()
        """
        _response = self._raw_client.list_all_expense_claims_admin(request_options=request_options)
        return _response.data

    def approve_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Approves the expense. Reuses the multi-level approval chain if one is configured (may set the claim to `Processing` until all levels approve). Optional `{"reason":"…"}`.

        Parameters
        ----------
        id : int
            Resource ID

        reason : typing.Optional[str]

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
        )
        client.expenses.approve_an_expense_claim_admin_manager(
            id=1,
        )
        """
        _response = self._raw_client.approve_an_expense_claim_admin_manager(
            id, reason=reason, request_options=request_options
        )
        return _response.data

    def reject_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        reason : typing.Optional[str]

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
        )
        client.expenses.reject_an_expense_claim_admin_manager(
            id=1,
        )
        """
        _response = self._raw_client.reject_an_expense_claim_admin_manager(
            id, reason=reason, request_options=request_options
        )
        return _response.data


class AsyncExpensesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExpensesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExpensesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExpensesClient
        """
        return self._raw_client

    async def get_user_expenses(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExpensesResponse:
        """
        Retrieves the current user's expense requests (up to 100 most recent).
        Results include category, payment method, and currency details.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExpensesResponse
            List of user expenses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.expenses.get_user_expenses()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_expenses(request_options=request_options)
        return _response.data

    async def add_expense_with_optional_receipt_upload(
        self,
        *,
        payment_method: int,
        payee: str,
        category: int,
        id: typing.Optional[int] = OMIT,
        expense_date: typing.Optional[dt.date] = OMIT,
        transaction_no: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        currency: typing.Optional[int] = OMIT,
        amount: typing.Optional[float] = OMIT,
        receipt: typing.Optional[str] = OMIT,
        receipt_filename: typing.Optional[str] = OMIT,
        receipt2: typing.Optional[str] = OMIT,
        receipt2filename: typing.Optional[str] = OMIT,
        receipt3: typing.Optional[str] = OMIT,
        receipt3filename: typing.Optional[str] = OMIT,
        attachment1: typing.Optional[str] = OMIT,
        attachment2: typing.Optional[str] = OMIT,
        attachment3: typing.Optional[str] = OMIT,
        status: typing.Optional[ExpenseStatus] = OMIT,
        category_name: typing.Optional[str] = OMIT,
        payment_method_name: typing.Optional[str] = OMIT,
        currency_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Expense:
        """
        Create a new expense request with optional receipt image upload.

        **Receipt Upload for Mobile Apps (Flutter, React Native, etc.)**:
        You can include receipt images captured via camera directly in the JSON payload
        using base64 encoding. This eliminates the need for a separate file upload step.

        **Supported formats**: jpg, jpeg, png, gif, bmp, webp, heic, heif
        **Maximum file size**: 10MB per image
        **Maximum attachments**: 3 receipts per expense

        **Base64 Format Options**:
        - With data URI: `"data:image/jpeg;base64,/9j/4AAQ..."`
        - Raw base64: `"/9j/4AAQSkZJRg..."`

        **Alternative: Separate File Upload**:
        You can also upload files separately using `/expenses/file-upload`
        and reference the returned filename in `attachment1`, `attachment2`, or `attachment3`.

        Parameters
        ----------
        payment_method : int
            Payment method ID (from /expense/payment-methods)

        payee : str
            Vendor/payee name

        category : int
            Expense category ID (from /expense/categories)

        id : typing.Optional[int]

        expense_date : typing.Optional[dt.date]
            Date of the expense

        transaction_no : typing.Optional[str]
            Transaction reference number

        notes : typing.Optional[str]
            Additional notes about the expense

        currency : typing.Optional[int]
            Currency ID

        amount : typing.Optional[float]
            Expense amount

        receipt : typing.Optional[str]
            Base64-encoded receipt image (primary attachment).
            Accepts data URI format (data:image/jpeg;base64,...) or raw base64 string.
            Ideal for camera-captured images from mobile apps (Flutter, React Native).

        receipt_filename : typing.Optional[str]
            Optional original filename for the receipt

        receipt2 : typing.Optional[str]
            Base64-encoded second receipt image (optional)

        receipt2filename : typing.Optional[str]
            Optional filename for second receipt

        receipt3 : typing.Optional[str]
            Base64-encoded third receipt image (optional)

        receipt3filename : typing.Optional[str]
            Optional filename for third receipt

        attachment1 : typing.Optional[str]
            Saved filename of first attachment (returned after save)

        attachment2 : typing.Optional[str]
            Saved filename of second attachment

        attachment3 : typing.Optional[str]
            Saved filename of third attachment

        status : typing.Optional[ExpenseStatus]
            Approval status of the expense

        category_name : typing.Optional[str]
            Category name (populated in responses)

        payment_method_name : typing.Optional[str]
            Payment method name (populated in responses)

        currency_name : typing.Optional[str]
            Currency code (populated in responses)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Expense
            Expense created successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.expenses.add_expense_with_optional_receipt_upload(
                expense_date=datetime.date.fromisoformat(
                    "2026-04-06",
                ),
                payment_method=1,
                payee="Office Supplies Inc",
                category=1,
                notes="Office supplies for Q2",
                currency=1,
                amount=125.5,
                receipt="data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD...",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_expense_with_optional_receipt_upload(
            payment_method=payment_method,
            payee=payee,
            category=category,
            id=id,
            expense_date=expense_date,
            transaction_no=transaction_no,
            notes=notes,
            currency=currency,
            amount=amount,
            receipt=receipt,
            receipt_filename=receipt_filename,
            receipt2=receipt2,
            receipt2filename=receipt2filename,
            receipt3=receipt3,
            receipt3filename=receipt3filename,
            attachment1=attachment1,
            attachment2=attachment2,
            attachment3=attachment3,
            status=status,
            category_name=category_name,
            payment_method_name=payment_method_name,
            currency_name=currency_name,
            request_options=request_options,
        )
        return _response.data

    async def get_expense_categories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExpenseCategoriesResponse:
        """
        Retrieves all available expense categories.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExpenseCategoriesResponse
            List of expense categories

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.expenses.get_expense_categories()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_expense_categories(request_options=request_options)
        return _response.data

    async def get_payment_methods(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExpensePaymentMethodsResponse:
        """
        Retrieves all available payment methods.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExpensePaymentMethodsResponse
            List of payment methods

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.expenses.get_payment_methods()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payment_methods(request_options=request_options)
        return _response.data

    async def upload_expense_attachment_multipart(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PostExpensesFileUploadResponse:
        """
        Upload an expense attachment using multipart form data.
        This is an alternative to base64 encoding in the expense submission.

        After uploading, use the returned filename in `attachment1`, `attachment2`,
        or `attachment3` fields when creating an expense.

        **Note**: For mobile apps, consider using the base64 `receipt` field
        in POST /expense instead for a simpler single-request workflow.

        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExpensesFileUploadResponse
            File uploaded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.expenses.upload_expense_attachment_multipart()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_expense_attachment_multipart(
            file=file, request_options=request_options
        )
        return _response.data

    async def list_all_expense_claims_admin(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Admin/manager — lists all expense claims for review/approval.

        Parameters
        ----------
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
        )


        async def main() -> None:
            await client.expenses.list_all_expense_claims_admin()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_expense_claims_admin(request_options=request_options)
        return _response.data

    async def approve_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Approves the expense. Reuses the multi-level approval chain if one is configured (may set the claim to `Processing` until all levels approve). Optional `{"reason":"…"}`.

        Parameters
        ----------
        id : int
            Resource ID

        reason : typing.Optional[str]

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
        )


        async def main() -> None:
            await client.expenses.approve_an_expense_claim_admin_manager(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_an_expense_claim_admin_manager(
            id, reason=reason, request_options=request_options
        )
        return _response.data

    async def reject_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        reason : typing.Optional[str]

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
        )


        async def main() -> None:
            await client.expenses.reject_an_expense_claim_admin_manager(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_an_expense_claim_admin_manager(
            id, reason=reason, request_options=request_options
        )
        return _response.data
