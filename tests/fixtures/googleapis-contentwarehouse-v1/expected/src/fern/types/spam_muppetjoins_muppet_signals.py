

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SpamMuppetjoinsMuppetSignals(UniversalBaseModel):
    hacked_date_nautilus: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="hackedDateNautilus"), pydantic.Field(alias="hackedDateNautilus")
    ] = None
    hacked_date_raiden: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="hackedDateRaiden"), pydantic.Field(alias="hackedDateRaiden")
    ] = None
    raiden_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="raidenScore"), pydantic.Field(alias="raidenScore")
    ] = None
    site: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
