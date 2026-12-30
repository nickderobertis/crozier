

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .weboftrust_live_result_doc_boost_data import WeboftrustLiveResultDocBoostData
from .weboftrust_live_result_provider_doc_attachment import WeboftrustLiveResultProviderDocAttachment


class WeboftrustLiveResultsDocAttachments(UniversalBaseModel):
    """
    Message to which we attach to web documents in order to decide which LiveResult to trigger. Next ID: 3
    """

    doc_boost: typing_extensions.Annotated[
        typing.Optional[typing.List[WeboftrustLiveResultDocBoostData]],
        FieldMetadata(alias="docBoost"),
        pydantic.Field(
            alias="docBoost",
            description="Information about potential rank boosting for the document by virtue of its Live Result feed.",
        ),
    ] = None
    """
    Information about potential rank boosting for the document by virtue of its Live Result feed.
    """

    provider_attachment: typing_extensions.Annotated[
        typing.Optional[typing.List[WeboftrustLiveResultProviderDocAttachment]],
        FieldMetadata(alias="providerAttachment"),
        pydantic.Field(
            alias="providerAttachment", description="Identifies a Live Result which is to be attached to the document."
        ),
    ] = None
    """
    Identifies a Live Result which is to be attached to the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
