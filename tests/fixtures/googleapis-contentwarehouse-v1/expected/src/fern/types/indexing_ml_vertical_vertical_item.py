

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingMlVerticalVerticalItem(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique ID.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description name.
    """

    petacat_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="petacatId"),
        pydantic.Field(alias="petacatId", description="The corresponding Petacat ID."),
    ] = None
    """
    The corresponding Petacat ID.
    """

    probability: typing.Optional[float] = pydantic.Field(default=None)
    """
    The probability of the vertical, whose value is in [0.0, 1.0].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
