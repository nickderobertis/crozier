

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationReferenceDiscussion(UniversalBaseModel):
    """
    If this is a source document, the levels of discussion of the references this document cites.
    """

    level: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Level"), pydantic.Field(alias="Level")
    ] = None
    target_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="TargetID"), pydantic.Field(alias="TargetID")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
