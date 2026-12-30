

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.expense import Expense
from ..types.expense_status import ExpenseStatus
from .types.get_expense_categories_response import GetExpenseCategoriesResponse
from .types.get_expense_payment_methods_response import GetExpensePaymentMethodsResponse
from .types.get_expenses_response import GetExpensesResponse
from .types.post_expenses_file_upload_response import PostExpensesFileUploadResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExpensesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_user_expenses(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetExpensesResponse]:
        """
        Retrieves the current user's expense requests (up to 100 most recent).
        Results include category, payment method, and currency details.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetExpensesResponse]
            List of user expenses
        """
        _response = self._client_wrapper.httpx_client.request(
            "expenses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExpensesResponse,
                    parse_obj_as(
                        type_=GetExpensesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[Expense]:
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
        HttpResponse[Expense]
            Expense created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "expense",
            method="POST",
            json={
                "id": id,
                "expense_date": expense_date,
                "payment_method": payment_method,
                "transaction_no": transaction_no,
                "payee": payee,
                "category": category,
                "notes": notes,
                "currency": currency,
                "amount": amount,
                "receipt": receipt,
                "receipt_filename": receipt_filename,
                "receipt2": receipt2,
                "receipt2_filename": receipt2filename,
                "receipt3": receipt3,
                "receipt3_filename": receipt3filename,
                "attachment1": attachment1,
                "attachment2": attachment2,
                "attachment3": attachment3,
                "status": status,
                "category_Name": category_name,
                "payment_method_Name": payment_method_name,
                "currency_Name": currency_name,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Expense,
                    parse_obj_as(
                        type_=Expense,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_expense_categories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetExpenseCategoriesResponse]:
        """
        Retrieves all available expense categories.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetExpenseCategoriesResponse]
            List of expense categories
        """
        _response = self._client_wrapper.httpx_client.request(
            "expense/categories",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExpenseCategoriesResponse,
                    parse_obj_as(
                        type_=GetExpenseCategoriesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_payment_methods(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetExpensePaymentMethodsResponse]:
        """
        Retrieves all available payment methods.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetExpensePaymentMethodsResponse]
            List of payment methods
        """
        _response = self._client_wrapper.httpx_client.request(
            "expense/payment-methods",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExpensePaymentMethodsResponse,
                    parse_obj_as(
                        type_=GetExpensePaymentMethodsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def upload_expense_attachment_multipart(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostExpensesFileUploadResponse]:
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
        HttpResponse[PostExpensesFileUploadResponse]
            File uploaded successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "expenses/file-upload",
            method="POST",
            data={},
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostExpensesFileUploadResponse,
                    parse_obj_as(
                        type_=PostExpensesFileUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_all_expense_claims_admin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Admin/manager — lists all expense claims for review/approval.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "expenses/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def approve_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"expense/{encode_path_param(id)}/approve",
            method="POST",
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def reject_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"expense/{encode_path_param(id)}/reject",
            method="POST",
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawExpensesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_user_expenses(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetExpensesResponse]:
        """
        Retrieves the current user's expense requests (up to 100 most recent).
        Results include category, payment method, and currency details.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetExpensesResponse]
            List of user expenses
        """
        _response = await self._client_wrapper.httpx_client.request(
            "expenses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExpensesResponse,
                    parse_obj_as(
                        type_=GetExpensesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[Expense]:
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
        AsyncHttpResponse[Expense]
            Expense created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "expense",
            method="POST",
            json={
                "id": id,
                "expense_date": expense_date,
                "payment_method": payment_method,
                "transaction_no": transaction_no,
                "payee": payee,
                "category": category,
                "notes": notes,
                "currency": currency,
                "amount": amount,
                "receipt": receipt,
                "receipt_filename": receipt_filename,
                "receipt2": receipt2,
                "receipt2_filename": receipt2filename,
                "receipt3": receipt3,
                "receipt3_filename": receipt3filename,
                "attachment1": attachment1,
                "attachment2": attachment2,
                "attachment3": attachment3,
                "status": status,
                "category_Name": category_name,
                "payment_method_Name": payment_method_name,
                "currency_Name": currency_name,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Expense,
                    parse_obj_as(
                        type_=Expense,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_expense_categories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetExpenseCategoriesResponse]:
        """
        Retrieves all available expense categories.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetExpenseCategoriesResponse]
            List of expense categories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "expense/categories",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExpenseCategoriesResponse,
                    parse_obj_as(
                        type_=GetExpenseCategoriesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_payment_methods(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetExpensePaymentMethodsResponse]:
        """
        Retrieves all available payment methods.
        Use the returned `id` when submitting an expense.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetExpensePaymentMethodsResponse]
            List of payment methods
        """
        _response = await self._client_wrapper.httpx_client.request(
            "expense/payment-methods",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExpensePaymentMethodsResponse,
                    parse_obj_as(
                        type_=GetExpensePaymentMethodsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def upload_expense_attachment_multipart(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostExpensesFileUploadResponse]:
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
        AsyncHttpResponse[PostExpensesFileUploadResponse]
            File uploaded successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "expenses/file-upload",
            method="POST",
            data={},
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostExpensesFileUploadResponse,
                    parse_obj_as(
                        type_=PostExpensesFileUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_all_expense_claims_admin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Admin/manager — lists all expense claims for review/approval.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "expenses/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def approve_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"expense/{encode_path_param(id)}/approve",
            method="POST",
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def reject_an_expense_claim_admin_manager(
        self, id: int, *, reason: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"expense/{encode_path_param(id)}/reject",
            method="POST",
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
