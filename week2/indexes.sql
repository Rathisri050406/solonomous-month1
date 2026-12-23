
-- Week 2: PostgreSQL Indexes and EXPLAIN

-- 1. Create a table with 100000 records
DROP TABLE IF EXISTS test_big;

CREATE TABLE test_big AS
SELECT generate_series(1, 100000);

-- 2. Rename the column
ALTER TABLE test_big
RENAME COLUMN generate_series TO id;

-- 3. Check query plan before creating index
EXPLAIN
SELECT * FROM test_big WHERE id = 500;

-- 4. Create index
CREATE INDEX test_big_id_idx
ON test_big(id);

-- 5. Check query plan after creating index
EXPLAIN
SELECT * FROM test_big WHERE id = 500;

-- 6. Analyze actual query performance
EXPLAIN ANALYZE
SELECT * FROM test_big WHERE id = 500;
