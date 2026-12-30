

import typing

from .colombian_identification_schema import ColombianIdentificationSchema
from .mexican_identification_schema import MexicanIdentificationSchema
from .usa_identification_schema import UsaIdentificationSchema

AuthorizedAgentSchemaIdentity = typing.Union[
    ColombianIdentificationSchema, MexicanIdentificationSchema, UsaIdentificationSchema
]
