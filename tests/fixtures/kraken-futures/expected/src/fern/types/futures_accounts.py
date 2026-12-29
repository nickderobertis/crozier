

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FuturesAccounts(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the futures account as the account pair.
    """

    available_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="availableMargin"),
        pydantic.Field(
            alias="availableMargin",
            description="The amount of currency in the holding account in the quote currency of the name pair.",
        ),
    ] = None
    """
    The amount of currency in the holding account in the quote currency of the name pair.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
