

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vending_consumer_proto_trusted_genome_annotation import VendingConsumerProtoTrustedGenomeAnnotation


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationLocalizedTrustedGenome(UniversalBaseModel):
    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The chosen language
    """

    localized_tg: typing_extensions.Annotated[
        typing.Optional[VendingConsumerProtoTrustedGenomeAnnotation],
        FieldMetadata(alias="localizedTg"),
        pydantic.Field(alias="localizedTg", description="The TG tags matching the locale of the doc, if available"),
    ] = None
    """
    The TG tags matching the locale of the doc, if available
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
