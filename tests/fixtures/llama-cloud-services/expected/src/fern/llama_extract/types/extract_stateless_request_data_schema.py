

import typing

from .extract_stateless_request_data_schema_zero_value import ExtractStatelessRequestDataSchemaZeroValue

ExtractStatelessRequestDataSchema = typing.Union[
    typing.Dict[str, typing.Optional[ExtractStatelessRequestDataSchemaZeroValue]], str
]
