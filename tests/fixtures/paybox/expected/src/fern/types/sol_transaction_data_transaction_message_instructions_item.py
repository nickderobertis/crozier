

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SolTransactionDataTransactionMessageInstructionsItem(UniversalBaseModel):
    accounts: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Accounts involved in the instruction
    """

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data for the instruction
    """

    program_id_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="programIdIndex"),
        pydantic.Field(alias="programIdIndex", description="Index of the program ID"),
    ] = None
    """
    Index of the program ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
