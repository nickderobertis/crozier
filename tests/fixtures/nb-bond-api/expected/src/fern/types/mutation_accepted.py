

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mutation_accepted_resource import MutationAcceptedResource
from .mutation_accepted_status import MutationAcceptedStatus
from .mutation_accepted_transaction import MutationAcceptedTransaction


class MutationAccepted(UniversalBaseModel):
    """
    The transaction was broadcast or mined, but the read projection did not catch up within the bounded response wait. Re-fetch the identified resource after the next SSE event.
    """

    status: MutationAcceptedStatus
    projection_pending: typing_extensions.Annotated[
        bool, FieldMetadata(alias="projectionPending"), pydantic.Field(alias="projectionPending")
    ]
    transaction: MutationAcceptedTransaction
    resource: MutationAcceptedResource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
