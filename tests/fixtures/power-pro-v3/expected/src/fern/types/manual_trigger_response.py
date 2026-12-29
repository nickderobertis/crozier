

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .manual_trigger_response_results_item import ManualTriggerResponseResultsItem


class ManualTriggerResponse(UniversalBaseModel):
    results: typing.Optional[typing.List[ManualTriggerResponseResultsItem]] = None
    total_applied: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalApplied"), pydantic.Field(alias="totalApplied")
    ] = None
    total_skipped: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalSkipped"), pydantic.Field(alias="totalSkipped")
    ] = None
    total_errors: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalErrors"), pydantic.Field(alias="totalErrors")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
