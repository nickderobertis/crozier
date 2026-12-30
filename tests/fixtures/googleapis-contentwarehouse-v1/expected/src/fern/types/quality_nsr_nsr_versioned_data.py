

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNsrNsrVersionedData(UniversalBaseModel):
    """
    Versioned NSR score data.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The corresponding NSR value.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionId"),
        pydantic.Field(
            alias="versionId", description="The unique id of the version, preferably just scaled: 19.1 x 10 = 191."
        ),
    ] = None
    """
    The unique id of the version, preferably just scaled: 19.1 x 10 = 191.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
