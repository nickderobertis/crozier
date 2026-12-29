

import typing

from ...types.declaration_post2024ect_data_request import DeclarationPost2024EctDataRequest
from ...types.declaration_post2024mentor_data_request import DeclarationPost2024MentorDataRequest
from ...types.declaration_pre2025data_request import DeclarationPre2025DataRequest

DeclarationCreateRequestData = typing.Union[
    DeclarationPre2025DataRequest, DeclarationPost2024EctDataRequest, DeclarationPost2024MentorDataRequest
]
