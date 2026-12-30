

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdjacentAppInfoSubscriptionFilterCriteria(UniversalBaseModel):
    """
    List of filtering criteria for the subscription. Any filtering criteria from below, which is included in the request, shall also be included in the response.
    """

    app_instance_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appInstanceId"), pydantic.Field(alias="appInstanceId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
