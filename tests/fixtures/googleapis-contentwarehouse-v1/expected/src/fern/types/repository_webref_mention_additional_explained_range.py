

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefMentionAdditionalExplainedRange(UniversalBaseModel):
    """
    Additional ranges covered by the mention. Next available tag: 5
    """

    begin: typing.Optional[int] = pydantic.Field(default=None)
    """
    Like begin/end, begin_token_index/end_token_index above.
    """

    begin_token_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="beginTokenIndex"), pydantic.Field(alias="beginTokenIndex")
    ] = None
    end: typing.Optional[int] = None
    end_token_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="endTokenIndex"), pydantic.Field(alias="endTokenIndex")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
