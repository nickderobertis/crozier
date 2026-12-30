

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestIdentifierType(enum.StrEnum):
    """
    <p>User data is identified by the email address used to create the end user account. The endpoint only accepts the <code>email</code> datatype if you selected <code>user</code> for <strong>Datatype</strong>.<br>
    <br>
    If you selected <code>visitor</code> for <strong>data_type</strong>, you can select 5 options for personal identifier types:</p>

    <ul>
        <li>
        <p><code>dcp_id</code> - Any ID used to identify targeting records in Optimizely.</p>
        </li>
        <li>
        <p><code>email</code> - The email address of a visitor.</p>
        </li>
        <li>
        <p><code>fullstack_id</code> - The unique identifier used for Full Stack experiments.</p>
        </li>
        <li>
        <p><code>optimizely_end_user_id</code> - An Optimizely generated user cookie.</p>
        </li>
        <li>
        <p><code>other</code> -&nbsp;Any other identifier that was uploaded to Optimizely.</p>
        </li>
    </ul>
    """

    EMAIL = "email"
    OPTIMIZELY_END_USER_ID = "optimizely_end_user_id"
    DCP_ID = "dcp_id"
    FULLSTACK_ID = "fullstack_id"
    OTHER = "other"

    def visit(
        self,
        email: typing.Callable[[], T_Result],
        optimizely_end_user_id: typing.Callable[[], T_Result],
        dcp_id: typing.Callable[[], T_Result],
        fullstack_id: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubjectAccessRequestIdentifierType.EMAIL:
            return email()
        if self is SubjectAccessRequestIdentifierType.OPTIMIZELY_END_USER_ID:
            return optimizely_end_user_id()
        if self is SubjectAccessRequestIdentifierType.DCP_ID:
            return dcp_id()
        if self is SubjectAccessRequestIdentifierType.FULLSTACK_ID:
            return fullstack_id()
        if self is SubjectAccessRequestIdentifierType.OTHER:
            return other()
