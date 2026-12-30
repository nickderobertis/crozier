

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNavboostGlueVoterTokenBitmapMessage(UniversalBaseModel):
    """
    Used for aggregating query unique voter_token during merging. We use 4 uint64(s) as a 256-bit bitmap to aggregate distinct voter_tokens in Glue model pipeline. Number of elements should always be either 0 or 4. As an optimization, we store the voter_token as a single uint64 if only one bit is set. See quality/navboost/speedy_glue/util/voter_token_bitmap.h for the class that manages operations on these bitmaps.
    """

    sub_range: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="subRange"), pydantic.Field(alias="subRange")
    ] = None
    voter_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="voterToken"), pydantic.Field(alias="voterToken")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
