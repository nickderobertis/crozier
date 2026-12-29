

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RetrievalMetadata(UniversalBaseModel):
    """
    Metadata returned to client when grounding is enabled.
    """

    google_search_dynamic_retrieval_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="googleSearchDynamicRetrievalScore"),
        pydantic.Field(
            alias="googleSearchDynamicRetrievalScore",
            description="Optional. Score indicating how likely information from google\n      search could help answer the prompt. The score is in the range [0, 1],\n      where 0 is the least likely and 1 is the most likely. This score is only\n      populated when google search grounding and dynamic retrieval is enabled.\n      It will be compared to the threshold to determine whether to trigger\n      Google search.",
        ),
    ] = None
    """
    Optional. Score indicating how likely information from google
          search could help answer the prompt. The score is in the range [0, 1],
          where 0 is the least likely and 1 is the most likely. This score is only
          populated when google search grounding and dynamic retrieval is enabled.
          It will be compared to the threshold to determine whether to trigger
          Google search.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
