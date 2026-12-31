

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .correction_field_ref import CorrectionFieldRef
from .release_correction_values import ReleaseCorrectionValues


class ReleaseCorrectionPatch(UniversalBaseModel):
    confirm_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[CorrectionFieldRef]],
        FieldMetadata(alias="confirmFields"),
        pydantic.Field(alias="confirmFields"),
    ] = None
    expected_revision: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="expectedRevision"), pydantic.Field(alias="expectedRevision")
    ] = None
    reset_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[CorrectionFieldRef]],
        FieldMetadata(alias="resetFields"),
        pydantic.Field(alias="resetFields"),
    ] = None
    values: ReleaseCorrectionValues

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
