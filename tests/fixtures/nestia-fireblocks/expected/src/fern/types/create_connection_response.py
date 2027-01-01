

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_metadata import SessionMetadata


class CreateConnectionResponse(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The ID of the Web3 connection initiated.
    """

    session_metadata: typing_extensions.Annotated[
        SessionMetadata,
        FieldMetadata(alias="sessionMetadata"),
        pydantic.Field(alias="sessionMetadata", description="Metadata of the Web3 connection (provided by the DApp)."),
    ]
    """
    Metadata of the Web3 connection (provided by the DApp).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
