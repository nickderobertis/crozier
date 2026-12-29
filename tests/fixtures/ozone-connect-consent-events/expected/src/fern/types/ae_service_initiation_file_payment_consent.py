

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_requested_execution_date import AeRequestedExecutionDate
from .ae_service_initiation_reference import AeServiceInitiationReference


class AeServiceInitiationFilePaymentConsent(UniversalBaseModel):
    """
    A Consent definition for defining Bulk/Batch Payments
    """

    file_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="FileType"),
        pydantic.Field(alias="FileType", description="Specifies the payment file type"),
    ]
    """
    Specifies the payment file type
    """

    file_hash: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="FileHash"),
        pydantic.Field(alias="FileHash", description="A base64 encoding of a SHA256 hash of the file to be uploaded."),
    ]
    """
    A base64 encoding of a SHA256 hash of the file to be uploaded.
    """

    file_reference: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationReference],
        FieldMetadata(alias="FileReference"),
        pydantic.Field(alias="FileReference"),
    ] = None
    number_of_transactions: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="NumberOfTransactions"),
        pydantic.Field(
            alias="NumberOfTransactions",
            description="Number of individual transactions contained in the payment information group.",
        ),
    ]
    """
    Number of individual transactions contained in the payment information group.
    """

    control_sum: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="ControlSum"),
        pydantic.Field(
            alias="ControlSum",
            description="Total of all individual amounts included in the group, irrespective of currencies.",
        ),
    ]
    """
    Total of all individual amounts included in the group, irrespective of currencies.
    """

    requested_execution_date: typing_extensions.Annotated[
        typing.Optional[AeRequestedExecutionDate],
        FieldMetadata(alias="RequestedExecutionDate"),
        pydantic.Field(alias="RequestedExecutionDate"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
