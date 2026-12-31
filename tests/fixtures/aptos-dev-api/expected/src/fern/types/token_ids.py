

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .token_id import TokenId


class TokenIds(UniversalBaseModel):
    token_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TokenId]],
        FieldMetadata(alias="tokenIds"),
        pydantic.Field(alias="tokenIds", description="List of token Ids "),
    ] = None
    """
    List of token Ids 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
