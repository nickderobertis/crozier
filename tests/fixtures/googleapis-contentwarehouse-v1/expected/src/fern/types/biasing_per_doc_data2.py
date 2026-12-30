

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .biasing_per_doc_data2biasing_field import BiasingPerDocData2BiasingField


class BiasingPerDocData2(UniversalBaseModel):
    """
    A replacement for BiasingPerDocData that is more efficient wrt size in the index.
    """

    biasing_field: typing_extensions.Annotated[
        typing.Optional[typing.List[BiasingPerDocData2BiasingField]],
        FieldMetadata(alias="biasingField"),
        pydantic.Field(alias="biasingField"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
