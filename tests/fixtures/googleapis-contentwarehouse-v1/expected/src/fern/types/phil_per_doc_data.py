

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhilPerDocData(UniversalBaseModel):
    phil_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PhilString"),
        pydantic.Field(alias="PhilString", description="phil data , approx 70 bytes for top 500M"),
    ] = None
    """
    phil data , approx 70 bytes for top 500M
    """

    phil_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="PhilVersion"), pydantic.Field(alias="PhilVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
