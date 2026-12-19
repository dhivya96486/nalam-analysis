
-- s1
SELECT ROUND(
    SUM(quantity * unit_price * (100 - discount_pct) / 100.0),
    2
)
FROM invoice_lines
JOIN invoices
ON invoice_lines.invoice_id = invoices.invoice_id
WHERE substr(invoice_date, 1, 4) = '2024';

-- s2
SELECT
    stores.region
FROM invoice_lines
JOIN invoices
    ON invoice_lines.invoice_id = invoices.invoice_id
JOIN stores
    ON invoices.store_id = stores.store_id
WHERE substr(invoices.invoice_date, 1, 4) = '2025'
GROUP BY stores.region
ORDER BY SUM(
    invoice_lines.quantity *
    invoice_lines.unit_price *
    (100 - invoice_lines.discount_pct) / 100.0
) DESC
LIMIT 1;

-- s3
SELECT
    products.product_name
FROM invoice_lines
JOIN invoices
    ON invoice_lines.invoice_id = invoices.invoice_id
JOIN products
    ON invoice_lines.product_id = products.product_id
WHERE substr(invoices.invoice_date, 1, 4) = '2025'
GROUP BY products.product_id, products.product_name
ORDER BY SUM(invoice_lines.quantity) DESC
LIMIT 1;

-- s4
SELECT ROUND(
    100.0 * SUM(
        CASE WHEN payment_mode = 'UPI' THEN 1 ELSE 0 END
    ) / COUNT(*),
    1
)
FROM invoices
WHERE substr(invoice_date, 1, 4) = '2025';

-- s5
SELECT stores.store_name
FROM invoice_lines
JOIN invoices
    ON invoice_lines.invoice_id = invoices.invoice_id
JOIN stores
    ON invoices.store_id = stores.store_id
WHERE substr(invoices.invoice_date, 1, 4) IN ('2024', '2025')
GROUP BY stores.store_id, stores.store_name
ORDER BY
    SUM(
        CASE
            WHEN substr(invoices.invoice_date, 1, 4) = '2025'
            THEN invoice_lines.quantity * invoice_lines.unit_price * (100 - invoice_lines.discount_pct) / 100.0
            ELSE 0
        END
    )
    -
    SUM(
        CASE
            WHEN substr(invoices.invoice_date, 1, 4) = '2024'
            THEN invoice_lines.quantity * invoice_lines.unit_price * (100 - invoice_lines.discount_pct) / 100.0
            ELSE 0
        END
    ) DESC
LIMIT 1;


-- s6
SELECT COUNT(*)
FROM products
WHERE (unit_price - unit_cost) > (unit_price * 0.40);

-- s7
SELECT SUM(target_revenue)
FROM targets
WHERE substr(month, 1, 4) = '2025';

-- s8
SELECT ROUND(
    AVG(line_count),
    2
)
FROM (
    SELECT
        invoice_lines.invoice_id,
        COUNT(*) AS line_count
    FROM invoice_lines
    JOIN invoices
        ON invoice_lines.invoice_id = invoices.invoice_id
    WHERE substr(invoices.invoice_date, 1, 4) = '2025'
    GROUP BY invoice_lines.invoice_id
);
