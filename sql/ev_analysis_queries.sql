-- Q1: Top 10 EV manufacturers by registration records

SELECT
    Make,
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY Make
ORDER BY total_records DESC
LIMIT 10;

-- Q2: Identify all distinct EV types

SELECT DISTINCT
    "Clean Alternative Fuel Vehicle Type"
FROM ev_population_cleaned
ORDER BY "Clean Alternative Fuel Vehicle Type";


-- Q3: Count registration records from Washington

SELECT
    COUNT(*) AS washington_records
FROM ev_population_cleaned
WHERE State = 'WA';


-- Q4: Identify distinct vehicle model years

SELECT DISTINCT
    "Model Year"
FROM ev_population_cleaned
ORDER BY "Model Year" ASC;


-- Q5: Top 10 vehicle models by registration records

SELECT
    Make,
    Model,
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY Make, Model
ORDER BY total_records DESC
LIMIT 10;


-- Q6: Count distinct EV manufacturers

SELECT
    COUNT(DISTINCT Make) AS total_manufacturers
FROM ev_population_cleaned;


-- Q7: Calculate average electric range

SELECT
    ROUND(AVG("Electric Range"), 2) AS average_electric_range
FROM ev_population_cleaned
WHERE "Electric Range" IS NOT NULL;


-- Q8: Find minimum and maximum electric range

SELECT
    MIN("Electric Range") AS minimum_range,
    MAX("Electric Range") AS maximum_range
FROM ev_population_cleaned;


-- Q9: Count registration records by EV type

SELECT
    "Clean Alternative Fuel Vehicle Type",
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY "Clean Alternative Fuel Vehicle Type"
ORDER BY total_records DESC;


-- Q10: Year-wise registration activity

SELECT
    Year,
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY Year
ORDER BY Year ASC;

-- Q11: Compare total transaction records with unique vehicles
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT "DOL Vehicle ID") AS unique_vehicles
FROM ev_population_cleaned;

-- Q12: Count records with and without a Sale Date
SELECT
    COUNT(*) AS total_records,
    COUNT("Sale Date") AS records_with_sale_date,
    COUNT(*) - COUNT("Sale Date") AS records_without_sale_date
FROM ev_population_cleaned;

-- Q13: Count EV transaction records by state
SELECT
    State,
    COUNT(*) AS total_records
FROM ev_population_cleaned
WHERE State IS NOT NULL
GROUP BY State
ORDER BY total_records DESC
LIMIT 10;

-- Q14: Compare BEV and PHEV transaction records
SELECT
    "Clean Alternative Fuel Vehicle Type" AS ev_type,
    COUNT(*) AS total_records,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ev_population_cleaned),
        2
    ) AS percentage
FROM ev_population_cleaned
GROUP BY "Clean Alternative Fuel Vehicle Type"
ORDER BY total_records DESC;

-- Q15: Manufacturers with above-average transaction records
SELECT
    Make,
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY Make
HAVING COUNT(*) > (
    SELECT AVG(manufacturer_records)
    FROM (
        SELECT COUNT(*) AS manufacturer_records
        FROM ev_population_cleaned
        GROUP BY Make
    )
)
ORDER BY total_records DESC;

-- Q16: Classify EV records by electric range
SELECT
    CASE
        WHEN "Electric Range" = 0 THEN 'Zero Range'
        WHEN "Electric Range" BETWEEN 1 AND 100 THEN '1-100 Miles'
        WHEN "Electric Range" BETWEEN 101 AND 200 THEN '101-200 Miles'
        WHEN "Electric Range" BETWEEN 201 AND 300 THEN '201-300 Miles'
        WHEN "Electric Range" > 300 THEN 'Above 300 Miles'
        ELSE 'Missing Range'
    END AS range_category,
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY range_category
ORDER BY total_records DESC;

-- Q17: Find the latest transaction year for each EV type
SELECT
    "Clean Alternative Fuel Vehicle Type" AS ev_type,
    MAX(Year) AS latest_transaction_year
FROM ev_population_cleaned
GROUP BY "Clean Alternative Fuel Vehicle Type"
ORDER BY latest_transaction_year DESC;

-- Q18: Find vehicle models with above-average transaction records
SELECT
    Make,
    Model,
    COUNT(*) AS total_records
FROM ev_population_cleaned
GROUP BY Make, Model
HAVING COUNT(*) > (
    SELECT AVG(model_records)
    FROM (
        SELECT COUNT(*) AS model_records
        FROM ev_population_cleaned
        GROUP BY Make, Model
    )
)
ORDER BY total_records DESC;

-- Q19: Top 10 cities by EV transaction activity using a CTE
WITH city_records AS (
    SELECT
        City,
        COUNT(*) AS total_records
    FROM ev_population_cleaned
    WHERE City IS NOT NULL
    GROUP BY City
)
SELECT
    City,
    total_records
FROM city_records
ORDER BY total_records DESC
LIMIT 10;

-- Q20: Rank manufacturers by transaction activity
SELECT
    Make,
    COUNT(*) AS total_records,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS manufacturer_rank
FROM ev_population_cleaned
GROUP BY Make
ORDER BY manufacturer_rank;

-- Q21: Calculate year-over-year change in transaction activity
WITH yearly_records AS (
    SELECT
        Year,
        COUNT(*) AS total_records
    FROM ev_population_cleaned
    GROUP BY Year
)
SELECT
    Year,
    total_records,
    LAG(total_records) OVER (
        ORDER BY Year
    ) AS previous_year_records,
    total_records - LAG(total_records) OVER (
        ORDER BY Year
    ) AS year_over_year_change
FROM yearly_records
ORDER BY Year;

-- Q22: Calculate manufacturer share of total transaction records
SELECT
    Make,
    COUNT(*) AS total_records,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM ev_population_cleaned),
        2
    ) AS percentage_share
FROM ev_population_cleaned
GROUP BY Make
ORDER BY total_records DESC
LIMIT 10;