

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMoneyCurrency(UniversalBaseModel):
    freebase_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="freebaseMid"),
        pydantic.Field(alias="freebaseMid", description="KG Currency mid"),
    ] = None
    """
    KG Currency mid
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
