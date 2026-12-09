CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    name VARCHAR(500) NOT NULL,
    price NUMERIC(10,2),
    rating VARCHAR(20),
    availability VARCHAR(50),
    product_url TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS unique_product_url
ON books (product_url)
WHERE product_url IS NOT NULL;