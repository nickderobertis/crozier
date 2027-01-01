

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .v3place_hosted import V3PlaceHosted


class V3Place(UniversalBaseModel):
    """
    Cluster deployment location based on the value provided in environment
    """

    single_az: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="singleAZ"),
        pydantic.Field(alias="singleAZ", description='Has to be true if the supportPackage.type is equal to "Basic"'),
    ]
    """
    Has to be true if the supportPackage.type is equal to "Basic"
    """

    hosted: typing.Optional[V3PlaceHosted] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
