

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resolve_batch_response_results_item_status import ResolveBatchResponseResultsItemStatus
from .resolved_prescription import ResolvedPrescription


class ResolveBatchResponseResultsItem(UniversalBaseModel):
    prescription_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="prescriptionId"), pydantic.Field(alias="prescriptionId")
    ] = None
    status: typing.Optional[ResolveBatchResponseResultsItemStatus] = None
    resolved: typing.Optional[ResolvedPrescription] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
