-- Задание 1. Количество заказов в доставке у каждого курьера.
SELECT
    c.login,
    COUNT(o."courierId") AS orders_in_delivery
FROM "Couriers" AS c
LEFT JOIN "Orders" AS o
    ON o."courierId" = c.id
    AND o."inDelivery" = TRUE
GROUP BY c.id, c.login
ORDER BY c.login;

-- Задание 2. Треки заказов и статусы по правилам задания.
SELECT
    track,
    CASE
        WHEN finished = TRUE THEN 2
        WHEN cancelled = TRUE THEN -1
        WHEN "inDelivery" = TRUE THEN 1
        ELSE 0
    END AS status
FROM "Orders"
ORDER BY track;
