import scrapy


class BooksSpider(scrapy.Spider):
    name = "books"

    start_urls = [
        "https://books.toscrape.com/"
    ]

    def parse(self, response):
        for book in response.css("article.product_pod"):
            rating_class = book.css(
                ".star-rating::attr(class)"
            ).get()

            rating = rating_class.split()[-1] if rating_class else None

            availability = book.css(
                ".availability"
            ).xpath("normalize-space(string(.))").get()

            yield {
                "name": book.css("h3 a::attr(title)").get(),
                "price": book.css(".price_color::text").get(),
                "rating": rating,
                "availability": availability,
                "product_url": response.urljoin(
                    book.css("h3 a::attr(href)").get()
                )
            }

        next_page = response.css("li.next a::attr(href)").get()

        if next_page:
            yield response.follow(next_page, callback=self.parse)
