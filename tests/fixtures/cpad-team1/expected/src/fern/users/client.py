

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_current_user_request_fields import GetCurrentUserRequestFields
from ..types.get_order_owner_request_fields import GetOrderOwnerRequestFields
from ..types.get_payment_owner_request_fields import GetPaymentOwnerRequestFields
from ..types.get_supplier_user_request_fields import GetSupplierUserRequestFields
from ..types.get_user_request_fields import GetUserRequestFields
from ..types.get_user_role_request_fields import GetUserRoleRequestFields
from ..types.list_user_media_request_fields import ListUserMediaRequestFields
from ..types.list_user_media_request_filter import ListUserMediaRequestFilter
from ..types.list_user_orders_request_fields import ListUserOrdersRequestFields
from ..types.list_user_orders_request_filter import ListUserOrdersRequestFilter
from ..types.list_user_payments_request_fields import ListUserPaymentsRequestFields
from ..types.list_user_payments_request_filter import ListUserPaymentsRequestFilter
from ..types.list_user_reviews_request_fields import ListUserReviewsRequestFields
from ..types.list_user_reviews_request_filter import ListUserReviewsRequestFilter
from ..types.list_users_request_fields import ListUsersRequestFields
from ..types.list_users_request_filter import ListUsersRequestFilter
from ..types.role import Role
from ..types.user import User
from ..types.user_attributes import UserAttributes
from ..types.user_relationships import UserRelationships
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.create_user_response import CreateUserResponse
from .types.get_current_user_response import GetCurrentUserResponse
from .types.get_order_owner_response import GetOrderOwnerResponse
from .types.get_payment_owner_response import GetPaymentOwnerResponse
from .types.get_user_response import GetUserResponse
from .types.list_user_media_response import ListUserMediaResponse
from .types.list_user_orders_response import ListUserOrdersResponse
from .types.list_user_payments_response import ListUserPaymentsResponse
from .types.list_user_reviews_response import ListUserReviewsResponse
from .types.list_users_response import ListUsersResponse


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def list_users(
        self,
        *,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        fields: typing.Optional[ListUsersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUsersRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUsersResponse:
        """
        List all users

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        fields : typing.Optional[ListUsersRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUsersRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUsersResponse
            Paginated collection of users

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.list_users()
        """
        _response = self._raw_client.list_users(
            page=page,
            limit=limit,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    def create_user(
        self,
        *,
        type: str,
        attributes: UserAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[UserRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUserResponse:
        """
        Create a user

        Parameters
        ----------
        type : str
            Resource type

        attributes : UserAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[UserRelationships]
            Related resources to this user resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUserResponse
            User created successfully

            The new user resource will be returned

        Examples
        --------
        from fern import FernApi, UserAttributes

        client = FernApi()
        client.users.create_user(
            type="type",
            attributes=UserAttributes(),
        )
        """
        _response = self._raw_client.create_user(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def get_user(
        self,
        id: str,
        *,
        fields: typing.Optional[GetUserRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUserResponse:
        """
        Get details about single user

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetUserRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserResponse
            specified user resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.get_user(
            id="id",
        )
        """
        _response = self._raw_client.get_user(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a user by its id

        Parameters
        ----------
        id : str
            Resource unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.delete_user(
            id="id",
        )
        """
        _response = self._raw_client.delete_user(id, request_options=request_options)
        return _response.data

    def update_user(
        self,
        id_: str,
        *,
        type: str,
        attributes: UserAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[UserRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Update user information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : UserAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[UserRelationships]
            Related resources to this user resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User information updated successfully

            User resource will be returned

            Then, A **NEW** authentication token will be set

        Examples
        --------
        from fern import FernApi, UserAttributes

        client = FernApi()
        client.users.update_user(
            id_="id",
            type="type",
            attributes=UserAttributes(),
        )
        """
        _response = self._raw_client.update_user(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def authenticate_user(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Authenticate user using email and password

        *master_access_token* will be set and it will be used for authorization

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User successfully authenticated

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.authenticate_user(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.authenticate_user(email=email, password=password, request_options=request_options)
        return _response.data

    def get_user_role(
        self,
        id: str,
        *,
        fields: typing.Optional[GetUserRoleRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Get user's role

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetUserRoleRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            User role resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.get_user_role(
            id="id",
        )
        """
        _response = self._raw_client.get_user_role(id, fields=fields, request_options=request_options)
        return _response.data

    def list_user_reviews(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserReviewsResponse:
        """
        List all reviews related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserReviewsRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserReviewsRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserReviewsResponse
            Paginated List of user reviews

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.list_user_reviews(
            id="id",
        )
        """
        _response = self._raw_client.list_user_reviews(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def list_user_media(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserMediaRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserMediaRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserMediaResponse:
        """
        List all media related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserMediaRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserMediaRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserMediaResponse
            Paginated List of user media

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.list_user_media(
            id="id",
        )
        """
        _response = self._raw_client.list_user_media(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def list_user_orders(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserOrdersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserOrdersRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserOrdersResponse:
        """
        List all orders related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserOrdersRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserOrdersRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserOrdersResponse
            Paginated List of user orders

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.list_user_orders(
            id="id",
        )
        """
        _response = self._raw_client.list_user_orders(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def list_user_payments(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserPaymentsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserPaymentsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserPaymentsResponse:
        """
        List all payments related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserPaymentsRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserPaymentsRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserPaymentsResponse
            Paginated List of user payments

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.list_user_payments(
            id="id",
        )
        """
        _response = self._raw_client.list_user_payments(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_current_user(
        self,
        *,
        fields: typing.Optional[GetCurrentUserRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCurrentUserResponse:
        """
        Get current user

        Parameters
        ----------
        fields : typing.Optional[GetCurrentUserRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCurrentUserResponse
            Current user resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.get_current_user()
        """
        _response = self._raw_client.get_current_user(fields=fields, request_options=request_options)
        return _response.data

    def get_supplier_user(
        self,
        id: str,
        *,
        fields: typing.Optional[GetSupplierUserRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Get the user related to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetSupplierUserRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.get_supplier_user(
            id="id",
        )
        """
        _response = self._raw_client.get_supplier_user(id, fields=fields, request_options=request_options)
        return _response.data

    def get_order_owner(
        self,
        id: str,
        *,
        fields: typing.Optional[GetOrderOwnerRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOrderOwnerResponse:
        """
        Get details about order owner

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetOrderOwnerRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrderOwnerResponse
            owner user resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.get_order_owner(
            id="id",
        )
        """
        _response = self._raw_client.get_order_owner(id, fields=fields, request_options=request_options)
        return _response.data

    def get_payment_owner(
        self,
        id: str,
        *,
        fields: typing.Optional[GetPaymentOwnerRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPaymentOwnerResponse:
        """
        Get the owner of the payment

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetPaymentOwnerRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPaymentOwnerResponse
            Payment owner

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.users.get_payment_owner(
            id="id",
        )
        """
        _response = self._raw_client.get_payment_owner(id, fields=fields, request_options=request_options)
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def list_users(
        self,
        *,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        fields: typing.Optional[ListUsersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUsersRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUsersResponse:
        """
        List all users

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        fields : typing.Optional[ListUsersRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUsersRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUsersResponse
            Paginated collection of users

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.list_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users(
            page=page,
            limit=limit,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    async def create_user(
        self,
        *,
        type: str,
        attributes: UserAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[UserRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUserResponse:
        """
        Create a user

        Parameters
        ----------
        type : str
            Resource type

        attributes : UserAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[UserRelationships]
            Related resources to this user resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUserResponse
            User created successfully

            The new user resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UserAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.create_user(
                type="type",
                attributes=UserAttributes(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def get_user(
        self,
        id: str,
        *,
        fields: typing.Optional[GetUserRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUserResponse:
        """
        Get details about single user

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetUserRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserResponse
            specified user resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.get_user(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a user by its id

        Parameters
        ----------
        id : str
            Resource unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.delete_user(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(id, request_options=request_options)
        return _response.data

    async def update_user(
        self,
        id_: str,
        *,
        type: str,
        attributes: UserAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[UserRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Update user information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : UserAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[UserRelationships]
            Related resources to this user resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User information updated successfully

            User resource will be returned

            Then, A **NEW** authentication token will be set

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UserAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.update_user(
                id_="id",
                type="type",
                attributes=UserAttributes(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def authenticate_user(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Authenticate user using email and password

        *master_access_token* will be set and it will be used for authorization

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User successfully authenticated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.authenticate_user(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.authenticate_user(
            email=email, password=password, request_options=request_options
        )
        return _response.data

    async def get_user_role(
        self,
        id: str,
        *,
        fields: typing.Optional[GetUserRoleRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Get user's role

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetUserRoleRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            User role resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.get_user_role(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_role(id, fields=fields, request_options=request_options)
        return _response.data

    async def list_user_reviews(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserReviewsResponse:
        """
        List all reviews related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserReviewsRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserReviewsRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserReviewsResponse
            Paginated List of user reviews

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.list_user_reviews(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_user_reviews(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def list_user_media(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserMediaRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserMediaRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserMediaResponse:
        """
        List all media related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserMediaRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserMediaRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserMediaResponse
            Paginated List of user media

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.list_user_media(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_user_media(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def list_user_orders(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserOrdersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserOrdersRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserOrdersResponse:
        """
        List all orders related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserOrdersRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserOrdersRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserOrdersResponse
            Paginated List of user orders

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.list_user_orders(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_user_orders(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def list_user_payments(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListUserPaymentsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListUserPaymentsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUserPaymentsResponse:
        """
        List all payments related to this user

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListUserPaymentsRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListUserPaymentsRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUserPaymentsResponse
            Paginated List of user payments

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.list_user_payments(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_user_payments(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_current_user(
        self,
        *,
        fields: typing.Optional[GetCurrentUserRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCurrentUserResponse:
        """
        Get current user

        Parameters
        ----------
        fields : typing.Optional[GetCurrentUserRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCurrentUserResponse
            Current user resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.get_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user(fields=fields, request_options=request_options)
        return _response.data

    async def get_supplier_user(
        self,
        id: str,
        *,
        fields: typing.Optional[GetSupplierUserRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Get the user related to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetSupplierUserRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.get_supplier_user(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_supplier_user(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_order_owner(
        self,
        id: str,
        *,
        fields: typing.Optional[GetOrderOwnerRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOrderOwnerResponse:
        """
        Get details about order owner

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetOrderOwnerRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrderOwnerResponse
            owner user resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.get_order_owner(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_order_owner(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_payment_owner(
        self,
        id: str,
        *,
        fields: typing.Optional[GetPaymentOwnerRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPaymentOwnerResponse:
        """
        Get the owner of the payment

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetPaymentOwnerRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPaymentOwnerResponse
            Payment owner

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.users.get_payment_owner(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payment_owner(id, fields=fields, request_options=request_options)
        return _response.data
