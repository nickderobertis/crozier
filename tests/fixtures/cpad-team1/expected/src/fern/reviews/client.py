

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_review_owner_request_fields import GetReviewOwnerRequestFields
from ..types.get_review_product_request_fields import GetReviewProductRequestFields
from ..types.get_review_request_fields import GetReviewRequestFields
from ..types.list_reviews_request_fields import ListReviewsRequestFields
from ..types.list_reviews_request_filter import ListReviewsRequestFilter
from ..types.product import Product
from ..types.review import Review
from ..types.review_attributes import ReviewAttributes
from ..types.review_relationships import ReviewRelationships
from ..types.user import User
from .raw_client import AsyncRawReviewsClient, RawReviewsClient
from .types.get_review_owner_response import GetReviewOwnerResponse
from .types.get_review_product_response import GetReviewProductResponse
from .types.get_review_response import GetReviewResponse
from .types.list_reviews_response import ListReviewsResponse


OMIT = typing.cast(typing.Any, ...)


class ReviewsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReviewsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReviewsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReviewsClient
        """
        return self._raw_client

    def list_reviews(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListReviewsResponse:
        """
        List all reviews

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListReviewsRequestFields]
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

        filter : typing.Optional[ListReviewsRequestFilter]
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
        ListReviewsResponse
            Paginated list of reviews

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.reviews.list_reviews()
        """
        _response = self._raw_client.list_reviews(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def create_review(
        self, *, data: typing.Optional[Review] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Create a Review

        Parameters
        ----------
        data : typing.Optional[Review]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User created successfully.

            The new review resource will be returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.reviews.create_review()
        """
        _response = self._raw_client.create_review(data=data, request_options=request_options)
        return _response.data

    def get_review(
        self,
        id: str,
        *,
        fields: typing.Optional[GetReviewRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetReviewResponse:
        """
        Get details about single review.

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetReviewRequestFields]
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
        GetReviewResponse
            Specified review resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.reviews.get_review(
            id="id",
        )
        """
        _response = self._raw_client.get_review(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_review(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Review by its id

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
        client.reviews.delete_review(
            id="id",
        )
        """
        _response = self._raw_client.delete_review(id, request_options=request_options)
        return _response.data

    def update_review(
        self,
        id_: str,
        *,
        type: str,
        attributes: ReviewAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[ReviewRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Update review information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : ReviewAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[ReviewRelationships]
            Related resources to this review

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Review information updated successfully.

        Examples
        --------
        from fern import FernApi, ReviewAttributes

        client = FernApi()
        client.reviews.update_review(
            id_="id",
            type="type",
            attributes=ReviewAttributes(
                content="content",
                rate=1.1,
            ),
        )
        """
        _response = self._raw_client.update_review(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def get_review_owner(
        self,
        id: str,
        *,
        fields: typing.Optional[GetReviewOwnerRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetReviewOwnerResponse:
        """
        Get details about the reviewer

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetReviewOwnerRequestFields]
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
        GetReviewOwnerResponse
            specified user resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.reviews.get_review_owner(
            id="id",
        )
        """
        _response = self._raw_client.get_review_owner(id, fields=fields, request_options=request_options)
        return _response.data

    def get_review_product(
        self,
        id: str,
        *,
        fields: typing.Optional[GetReviewProductRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetReviewProductResponse:
        """
        Get details about the review product

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetReviewProductRequestFields]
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
        GetReviewProductResponse
            Specified product resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.reviews.get_review_product(
            id="id",
        )
        """
        _response = self._raw_client.get_review_product(id, fields=fields, request_options=request_options)
        return _response.data


class AsyncReviewsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReviewsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReviewsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReviewsClient
        """
        return self._raw_client

    async def list_reviews(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListReviewsResponse:
        """
        List all reviews

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListReviewsRequestFields]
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

        filter : typing.Optional[ListReviewsRequestFilter]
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
        ListReviewsResponse
            Paginated list of reviews

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.reviews.list_reviews()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_reviews(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def create_review(
        self, *, data: typing.Optional[Review] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Create a Review

        Parameters
        ----------
        data : typing.Optional[Review]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User created successfully.

            The new review resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.reviews.create_review()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_review(data=data, request_options=request_options)
        return _response.data

    async def get_review(
        self,
        id: str,
        *,
        fields: typing.Optional[GetReviewRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetReviewResponse:
        """
        Get details about single review.

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetReviewRequestFields]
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
        GetReviewResponse
            Specified review resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.reviews.get_review(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_review(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_review(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Review by its id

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
            await client.reviews.delete_review(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_review(id, request_options=request_options)
        return _response.data

    async def update_review(
        self,
        id_: str,
        *,
        type: str,
        attributes: ReviewAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[ReviewRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Update review information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : ReviewAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[ReviewRelationships]
            Related resources to this review

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Review information updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ReviewAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.reviews.update_review(
                id_="id",
                type="type",
                attributes=ReviewAttributes(
                    content="content",
                    rate=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_review(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def get_review_owner(
        self,
        id: str,
        *,
        fields: typing.Optional[GetReviewOwnerRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetReviewOwnerResponse:
        """
        Get details about the reviewer

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetReviewOwnerRequestFields]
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
        GetReviewOwnerResponse
            specified user resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.reviews.get_review_owner(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_review_owner(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_review_product(
        self,
        id: str,
        *,
        fields: typing.Optional[GetReviewProductRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetReviewProductResponse:
        """
        Get details about the review product

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetReviewProductRequestFields]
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
        GetReviewProductResponse
            Specified product resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.reviews.get_review_product(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_review_product(id, fields=fields, request_options=request_options)
        return _response.data
