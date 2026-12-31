

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ToCollateralTransaction(UniversalBaseModel):
    asset: typing.Optional[str] = None
    amount: typing.Optional[str] = None
    src_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="srcAddress"), pydantic.Field(alias="srcAddress")
    ] = None
    src_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="srcTag"), pydantic.Field(alias="srcTag", description="optional")
    ] = None
    """
    optional
    """

    fee: typing.Optional[str] = pydantic.Field(default=None)
    """
    optional
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
