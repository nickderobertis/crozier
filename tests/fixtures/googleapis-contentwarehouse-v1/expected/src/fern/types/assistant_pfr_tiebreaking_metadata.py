

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantPfrTiebreakingMetadata(UniversalBaseModel):
    """
    Features used by the PrefulfillmentRanker's scorer exclusively to break ties.
    """

    fingerprint: typing.Optional[str] = None
    sorted_name_string: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sortedNameString"), pydantic.Field(alias="sortedNameString")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
