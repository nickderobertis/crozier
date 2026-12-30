

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocLanguageCombinationLanguage(UniversalBaseModel):
    """
    Weighted language
    """

    bcp47tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bcp47Tag"),
        pydantic.Field(
            alias="bcp47Tag",
            description="Bcp47 language code. Note, this is not the same as OceanCode used by goodoc::Document.",
        ),
    ] = None
    """
    Bcp47 language code. Note, this is not the same as OceanCode used by goodoc::Document.
    """

    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    Weight of language. This specifies how likely it is to see the language in the input text. The values don't have to add up to 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
