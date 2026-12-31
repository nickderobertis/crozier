

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_metadata import PolicyMetadata
from .policy_rule import PolicyRule


class DraftResponse(UniversalBaseModel):
    """
    Response object for draft operations
    """

    status: str = pydantic.Field()
    """
    Operation status
    """

    rules: typing.List[PolicyRule] = pydantic.Field()
    """
    Draft rules
    """

    draft_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="draftId"), pydantic.Field(alias="draftId", description="Draft unique id")
    ]
    """
    Draft unique id
    """

    metadata: PolicyMetadata

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
