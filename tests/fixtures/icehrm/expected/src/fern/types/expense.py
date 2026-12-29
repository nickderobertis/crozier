

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .expense_status import ExpenseStatus


class Expense(UniversalBaseModel):
    """
    Expense submission with optional receipt image upload.

    **Receipt Upload (Mobile App Support)**:
    Use the `receipt` field to upload a receipt image captured via camera.
    Supports base64-encoded images with or without data URI prefix.

    Examples:
    - With data URI: `"data:image/jpeg;base64,/9j/4AAQ..."`
    - Raw base64: `"/9j/4AAQSkZJRg..."`

    Supported formats: jpg, jpeg, png, gif, bmp, webp, heic, heif
    Maximum file size: 10MB
    """

    id: typing.Optional[int] = None
    expense_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Date of the expense
    """

    payment_method: int = pydantic.Field()
    """
    Payment method ID (from /expense/payment-methods)
    """

    transaction_no: typing.Optional[str] = pydantic.Field(default=None)
    """
    Transaction reference number
    """

    payee: str = pydantic.Field()
    """
    Vendor/payee name
    """

    category: int = pydantic.Field()
    """
    Expense category ID (from /expense/categories)
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional notes about the expense
    """

    currency: typing.Optional[int] = pydantic.Field(default=None)
    """
    Currency ID
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    Expense amount
    """

    receipt: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64-encoded receipt image (primary attachment).
    Accepts data URI format (data:image/jpeg;base64,...) or raw base64 string.
    Ideal for camera-captured images from mobile apps (Flutter, React Native).
    """

    receipt_filename: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional original filename for the receipt
    """

    receipt2: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64-encoded second receipt image (optional)
    """

    receipt2filename: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="receipt2_filename"),
        pydantic.Field(alias="receipt2_filename", description="Optional filename for second receipt"),
    ] = None
    """
    Optional filename for second receipt
    """

    receipt3: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64-encoded third receipt image (optional)
    """

    receipt3filename: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="receipt3_filename"),
        pydantic.Field(alias="receipt3_filename", description="Optional filename for third receipt"),
    ] = None
    """
    Optional filename for third receipt
    """

    attachment1: typing.Optional[str] = pydantic.Field(default=None)
    """
    Saved filename of first attachment (returned after save)
    """

    attachment2: typing.Optional[str] = pydantic.Field(default=None)
    """
    Saved filename of second attachment
    """

    attachment3: typing.Optional[str] = pydantic.Field(default=None)
    """
    Saved filename of third attachment
    """

    status: typing.Optional[ExpenseStatus] = pydantic.Field(default=None)
    """
    Approval status of the expense
    """

    category_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="category_Name"),
        pydantic.Field(alias="category_Name", description="Category name (populated in responses)"),
    ] = None
    """
    Category name (populated in responses)
    """

    payment_method_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="payment_method_Name"),
        pydantic.Field(alias="payment_method_Name", description="Payment method name (populated in responses)"),
    ] = None
    """
    Payment method name (populated in responses)
    """

    currency_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currency_Name"),
        pydantic.Field(alias="currency_Name", description="Currency code (populated in responses)"),
    ] = None
    """
    Currency code (populated in responses)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
