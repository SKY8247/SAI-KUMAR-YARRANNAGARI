CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, customer_name TEXT, city TEXT);
CREATE TABLE products (product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT);
CREATE TABLE order_items (order_id INTEGER, product_id INTEGER, quantity INTEGER, unit_price REAL);
INSERT INTO customers VALUES (1,'Ananya','Hyderabad'),(2,'Rahul','Bengaluru'),(3,'Priya','Hyderabad'),(4,'Arjun','Chennai'),(5,'Sneha','Bengaluru'),(6,'Vikram','Mumbai');
INSERT INTO products VALUES (1,'Laptop','Electronics'),(2,'Smartphone','Electronics'),(3,'Headphones','Electronics'),(4,'Office Chair','Furniture'),(5,'Shoes','Clothing');
INSERT INTO orders VALUES (101,1,'2025-01-05'),(102,2,'2025-01-18'),(103,1,'2025-02-02'),(104,3,'2025-02-14'),(105,4,'2025-03-01'),(106,5,'2025-03-11'),(107,2,'2025-03-20'),(108,6,'2025-04-02'),(109,3,'2025-04-15'),(110,5,'2025-05-01');
INSERT INTO order_items VALUES (101,1,1,65000),(101,3,2,3000),(102,2,1,25000),(103,4,2,12000),(104,2,2,25000),(105,5,2,2499),(106,1,1,65000),(107,3,3,3000),(108,4,4,12000),(109,1,1,65000),(110,2,1,25000);
