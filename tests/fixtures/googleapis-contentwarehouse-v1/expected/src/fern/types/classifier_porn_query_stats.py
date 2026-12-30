

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClassifierPornQueryStats(UniversalBaseModel):
    """
    QuerySats contains the information about the queries that users typed to search for this image.
    """

    query_text_porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryTextPornScore"),
        pydantic.Field(
            alias="queryTextPornScore",
            description="A query text porn score for the queries which have clicks to the image: query_text_porn_score := sum(clicks(query) * text_porn_score(query)) / sum(clicks(query))",
        ),
    ] = None
    """
    A query text porn score for the queries which have clicks to the image: query_text_porn_score := sum(clicks(query) * text_porn_score(query)) / sum(clicks(query))
    """

    total_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="totalClicks"), pydantic.Field(alias="totalClicks")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
