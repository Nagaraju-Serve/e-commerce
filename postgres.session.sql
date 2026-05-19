-- CREATE TABLE IF NOT EXISTS users(
--      id SERIAL PRIMARY KEY,
--      username VARCHAR(100),
--      pin VARCHAR(100)
-- )

-- INSERT INTO users(username, pin)
-- Values('maha pranavi', '3333');

-- INSERT INTO users (username, pin)
-- SELECT
--     'nagaraju_' || 'manideep_' || 'maha_pranavi_' || substr(md5(random()::text), 1, 5),
--     substr(md5(random()::text), 1, 10)
-- FROM generate_series(1, 200);

-- SELECT * FROM users;

-- SELECT COUNT(*) FROM users;
-- DELETE FROM users
-- WHERE id NOT IN (
--     SELECT MIN(id)
--     FROM users
--     GROUP BY username
-- );

-- SELECT username, COUNT(*)
-- FROM users
-- GROUP BY username
-- HAVING COUNT(*) > 1;

-- ALTER TABLE users
-- ADD CONSTRAINT users_username_unique UNIQUE (username);

-- UPDATE users
-- SET username = 'maha_mani' || id
-- WHERE username LIKE 'mahi_mani%';

-- DELETE FROM users
-- WHERE id = 1;

-- SELECT * FROM users;

-- ALTER TABLE users
-- ADD COLUMN user_id INTEGER REFERENCES products(id);

-- UPDATE users
-- SET user_id = id
-- WHERE id > 1;

-- SELECT users.username, products.name
-- FROM users
-- INNER JOIN products
-- ON users.user_id = products.id

-- CREATE TABLE orders (
-- id SERIAL PRIMARY KEY,
-- total NUMERIC,
-- user_id INTEGER REFERENCES users(id)
-- );

SELECT users.username, products.name
FROM users
INNER JOIN products
ON users.id = products.id;