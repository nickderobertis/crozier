

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_duration import AeDuration


class CbuaeProductTenor(UniversalBaseModel):
    """
    Product tenor
    """

    original_tenor: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="OriginalTenor"),
        pydantic.Field(alias="OriginalTenor", description="Original product tenor"),
    ] = None
    """
    Original product tenor
    """

    remaining_tenor: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="RemainingTenor"),
        pydantic.Field(alias="RemainingTenor", description="Original product tenor"),
    ] = None
    """
    Original product tenor
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
