

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiStructuredPhoneShortCode(UniversalBaseModel):
    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The phone code. See docs from mirrored proto: http://google3/ccc/grand_central/common/types.proto?l=70&rcl=241000760
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
