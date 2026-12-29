

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeProductFixedRateEndProperties(UniversalBaseModel):
    fixed_rate_end: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="FixedRateEnd"),
        pydantic.Field(alias="FixedRateEnd", description="Information on actions by LFI at end of fixed term period."),
    ] = None
    """
    Information on actions by LFI at end of fixed term period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
