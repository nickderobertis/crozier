

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .generated_set import GeneratedSet
from .resolved_prescription_lift import ResolvedPrescriptionLift


class ResolvedPrescription(UniversalBaseModel):
    prescription_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="prescriptionId"), pydantic.Field(alias="prescriptionId")
    ] = None
    lift: typing.Optional[ResolvedPrescriptionLift] = None
    sets: typing.Optional[typing.List[GeneratedSet]] = None
    notes: typing.Optional[str] = None
    rest_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="restSeconds"), pydantic.Field(alias="restSeconds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
