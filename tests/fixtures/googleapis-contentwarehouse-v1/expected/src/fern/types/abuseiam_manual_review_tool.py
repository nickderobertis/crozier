

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .abuseiam_manual_review_tool_name import AbuseiamManualReviewToolName


class AbuseiamManualReviewTool(UniversalBaseModel):
    experiment_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="experimentId"), pydantic.Field(alias="experimentId")
    ] = None
    name: typing.Optional[AbuseiamManualReviewToolName] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
