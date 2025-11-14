SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    o.order_id,
    o.order_date,
    o.status AS order_status,
    o.total_amount,
    o.city,
    o.state,
    oi.order_item_id,
    oi.product_id,
    p.name AS product_name,
    p.category AS product_category,
    oi.quantity,
    oi.unit_price,
    oi.line_amount,
    pay.payment_id,
    pay.payment_method,
    pay.payment_date,
    pay.amount AS payment_amount,
    pay.status AS payment_status
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
JOIN products AS p ON p.product_id = oi.product_id
JOIN payments AS pay ON pay.order_id = o.order_id;

