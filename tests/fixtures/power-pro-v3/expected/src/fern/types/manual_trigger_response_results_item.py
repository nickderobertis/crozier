

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .manual_trigger_response_results_item_result import ManualTriggerResponseResultsItemResult


class ManualTriggerResponseResultsItem(UniversalBaseModel):
    progression_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="progressionId"), pydantic.Field(alias="progressionId")
    ] = None
    lift_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="liftId"), pydantic.Field(alias="liftId")
    ] = None
    applied: typing.Optional[bool] = None
    skipped: typing.Optional[bool] = None
    result: typing.Optional[ManualTriggerResponseResultsItemResult] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
