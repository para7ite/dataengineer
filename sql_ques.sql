https://datalemur.com/questions/spotify-streaming-history

with cte1 as(

SELECT user_id, song_id, sum(song_plays) as total
FROM songs_history

group by user_id, song_id
),

cte2 as(

SELECT user_id, song_id, count(song_id) as total
FROM songs_weekly
where listen_time <= '2022-08-04 23:59:59'

group by user_id, song_id
),

cte3 as(

select * from cte1
union ALL
select * from cte2
)

select user_id, song_id, sum(total) as song_plays from cte3
group by user_id, song_id
order by song_plays desc;

https://datalemur.com/questions/amazon-shopping-spree

SELECT t1.user_id
FROM transactions AS T1
INNER JOIN transactions AS T2
  ON DATE(T2.transaction_date) = DATE(T1.transaction_date) + 1
INNER JOIN transactions AS T3
  ON DATE(T3.transaction_date) = DATE(T1.transaction_date) + 2
WHERE T1.user_id=T2.user_id and T1.user_id=T3.user_id

https://datalemur.com/questions/alibaba-compressed-mode

SELECT  item_count as mode FROM items_per_order
where order_occurrences = (select max(order_occurrences) FROM items_per_order)

https://datalemur.com/questions/duplicate-job-listings
with cte as (SELECT count(*) FROM job_listings
group by company_id,	title,	description
having count(job_id)>1)

select count(*) as duplicate_companies from cte

https://datalemur.com/questions/sql-avg-review-ratings

SELECT 
EXTRACT(MONTH FROM submit_date) as mth,
product_id as product,
round(avg(stars),2)  as avg_stars
FROM reviews
group by EXTRACT(MONTH FROM submit_date),product; --whichever col is used with agg func like avg will always come in group by 

https://datalemur.com/questions/final-account-balance

with cte as(SELECT account_id,
case
  when transaction_type = 'Deposit' then sum(amount)
  when transaction_type = 'Withdrawal' then sum(-1*amount)
  end as sign_amount
FROM transactions
group by account_id,transaction_type)

select account_id,sum(sign_amount) as final_balance from cte
group by account_id

SELECT
  account_id,
  SUM(
    CASE 
      WHEN transaction_type = 'Deposit' THEN amount
      ELSE -amount END
  ) AS final_balance
FROM transactions
GROUP BY account_id;

https://datalemur.com/questions/click-through-rate
SELECT app_id,
round((sum(case when event_type='click' then 1 else 0 end)*100.0)/sum(case when event_type='impression' then 1 else 0 end),2) as ctr
FROM events
WHERE timestamp >= '2022-01-01' 
  AND timestamp < '2023-01-01'
group by app_id

https://datalemur.com/questions/international-call-percentage
SELECT round(sum(case when c.country_id!=r.country_id then 1 else 0 end)*100.0/count(*),1) as international_calls_pct
FROM phone_calls pc
left join phone_info c on c.caller_id=pc.caller_id
left join phone_info r on r.caller_id=pc.receiver_id

/*--------------------------------------------------------------
|                   INPUT TABLE               |   PIVOTED TABLE
|---------------------------------------------|-----------------------------
| ID | Month | Sales |                        | ID | Jan Sales | Feb Sales |
|----|--------|--------|                      |----|-----------|-----------|
| 1  | Jan    | 5000  |                       | 1  |   5000    |   2000    |
| 2  | Jan    | 4000  |                       | 2  |   4000    |   1500    |
| 3  | Jan    | 3000  |                       | 3  |   3000    |   2000    |
| 1  | Feb    | 2000  |                       |     (No more rows)         |
| 2  | Feb    | 1500  |                       |
| 3  | Feb    | 2000  |                       |
----------------------------------------------------------------*/

SELECT
    ID,
    SUM(CASE WHEN Month = 'Jan' THEN Sales END) AS "Jan Sales",
    SUM(CASE WHEN Month = 'Feb' THEN Sales END) AS "Feb Sales"
FROM sales_table
GROUP BY ID;

--https://leetcode.com/problems/find-product-recommendation-pairs/submissions/1854680186/
select p1.product_id as product1_id,
p2.product_id as product2_id,
p3.category as product1_category,
p4.category as product2_category,
count(*) as customer_count
from
ProductPurchases p1
left join ProductPurchases p2 on p1.user_id=p2.user_id
left join ProductInfo p3 on p3.product_id=p1.product_id
left join ProductInfo p4 on p4.product_id=p2.product_id
where p1.product_id!=p2.product_id and p1.product_id < p2.product_id # p1<p2 because to remove (a,b) (b,a) 1 pair
group by p1.product_id,p2.product_id
having count(*)>=3
order by count(*) desc,p1.product_id,p2.product_id

--https://leetcode.com/problems/analyze-subscription-conversion/
SELECT user_id,
round(avg(case when activity_type='free_trial' then activity_duration else null end),2) as trial_avg_duration,
round(avg(case when activity_type='paid' then activity_duration else null end),2) as paid_avg_duration
FROM UserActivity
WHERE activity_type IN ('free_trial', 'paid') --this
GROUP BY user_id
HAVING COUNT(DISTINCT activity_type) = 2 --and this to select the category of ids if e.g present in this two certain category
ORDER BY user_id

--https://leetcode.com/problems/find-consistently-improving-employees/
# Write your MySQL query statement below
with cte as (select * ,
row_number() over (partition by employee_id order by review_date desc) as rn
from performance_reviews),

cte2 as(select distinct employee_id,
(select rating from cte where rn = 3 and employee_id=t1.employee_id) as 1st_rating,
(select rating from cte where rn = 2 and employee_id=t1.employee_id) as 2nd_rating,
(select rating from cte where rn = 1 and employee_id=t1.employee_id) as 3rd_rating 
from cte t1
)

select e.employee_id,e.name,(3rd_rating-1st_rating) as improvement_score from cte2
left join employees e on cte2.employee_id=e.employee_id 
where  1st_rating is not NULL and 2nd_rating is not NULL and 3rd_rating is not NULL and 1st_rating<2nd_rating and 2nd_rating<3rd_rating
order by improvement_score  desc , name 

--https://leetcode.com/problems/find-covid-recovery-patients/
select p.patient_id, p.patient_name, p.age, datediff(min(c1.test_date) , min(c.test_date)) as recovery_time

from covid_tests c

join covid_tests c1 
on c.patient_id = c1.patient_id 
and c.test_date < c1.test_date 
and c.result = 'Positive'
and c1.result = 'Negative'

join patients p 
on c.patient_id = p.patient_id

group by p.patient_id
order by recovery_time asc, p.patient_name asc;

--https://leetcode.com/problems/seasonal-sales-analysis/
WITH cte AS (
    SELECT 
        CASE 
            WHEN MONTH(sale_date) IN (12,1,2) THEN 'Winter'
            WHEN MONTH(sale_date) IN (3,4,5) THEN 'Spring'
            WHEN MONTH(sale_date) IN (6,7,8) THEN 'Summer'
            WHEN MONTH(sale_date) IN (9,10,11) THEN 'Fall'
        END AS season,
        p.category,
        SUM(quantity) AS total_quantity,
        SUM(quantity*price) AS total_revenue
    FROM sales s
    LEFT JOIN products p ON p.product_id = s.product_id
    GROUP BY 
        CASE 
            WHEN MONTH(sale_date) IN (12,1,2) THEN 'Winter'
            WHEN MONTH(sale_date) IN (3,4,5) THEN 'Spring'
            WHEN MONTH(sale_date) IN (6,7,8) THEN 'Summer'
            WHEN MONTH(sale_date) IN (9,10,11) THEN 'Fall'
        END,
        p.category
)

SELECT season , category , total_quantity , total_revenue
FROM (
    SELECT *,
        RANK() OVER (
            PARTITION BY season 
            ORDER BY total_quantity DESC, total_revenue DESC
        ) AS rnk
    FROM cte
) t
WHERE rnk = 1;

--https://leetcode.com/problems/find-drivers-with-improved-fuel-efficiency/
with cte as(select driver_id,
avg(case when month(trip_date) in (1,2,3,4,5,6) then distance_km/fuel_consumed end) as first_half_avg,
avg(case when month(trip_date) in (7,8,9,10,11,12) then distance_km/fuel_consumed end) as second_half_avg
from trips
group by driver_id)

select d.driver_id , d.driver_name  , round(first_half_avg,2) as  first_half_avg  , round(second_half_avg,2) as second_half_avg  , round(second_half_avg-first_half_avg,2) efficiency_improvement 
from cte
left join drivers d on d.driver_id=cte.driver_id
where first_half_avg is not null and second_half_avg is not null and second_half_avg>first_half_avg
order by efficiency_improvement desc,d.driver_name

--https://leetcode.com/problems/find-stores-with-inventory-imbalance/description/
with cte0 as ( --this count > remember
    SELECT *
    FROM inventory
    WHERE store_id IN (
        SELECT store_id
        FROM inventory
        GROUP BY store_id
        HAVING COUNT(product_name) > 2
        )
),
cte AS (
    SELECT
        store_id,
        product_name,
        price,
        SUM(quantity) AS tq
    FROM cte0
    GROUP BY store_id, product_name, price
),
cte1 AS (
    SELECT *,
        count(distinct product_name) as pc,
        RANK() OVER (PARTITION BY store_id ORDER BY price DESC) AS max_rnk
    FROM cte
),
cte2 AS (
    SELECT *,
        RANK() OVER (PARTITION BY store_id ORDER BY price ASC)  AS min_rnk
    FROM cte
)
SELECT 
cte1.store_id,
s.store_name,
s.location,
cte1.product_name as most_exp_product,
cte2.product_name as cheapest_product,
round(cte2.tq/cte1.tq,2) as imbalance_ratio
FROM cte1
left join cte2 on cte1.store_id=cte2.store_id
left join stores s on cte1.store_id=s.store_id
WHERE max_rnk = 1 and min_rnk = 1 and (cte2.tq/cte1.tq)>1 #and cte1.pc>1
order by round(cte2.tq/cte1.tq,2) desc

with cte as(select 
user_id,
reaction,
count(reaction) as rc,
row_number() over (partition by user_id order by count(reaction) desc) as rnk
from reactions
group by user_id,reaction)

--https://leetcode.com/problems/find-emotionally-consistent-users/description/
with cte as(select 
user_id,
reaction,
count(reaction) as rc,
row_number() over (partition by user_id order by count(reaction) desc) as rnk
from reactions
group by user_id,reaction)

select 
user_id,
reaction as dominant_reaction,
round(sum(case when rnk=1 then rc else 0 end)/sum(rc),2)  as reaction_ratio
from cte
group by user_id
having sum((case when rnk=1 then rc else 0 end))/sum(rc)>=0.6 and sum(rc)>=5
order by round((case when rnk=1 then rc else 0 end)/sum(rc),2) desc, user_id
--having cannont check if col is not in agg
--running sum with transaction amount
WITH txns AS (
    SELECT
        txn_id,
        txn_date,
        txn_type,
        amount,
        CASE
            WHEN txn_type = 'deposit'  THEN amount
            WHEN txn_type = 'withdraw' THEN -amount
        END AS amount_with_sign
    FROM transactions
)
SELECT
    txn_id,
    txn_date,
    txn_type,
    amount,
    amount_with_sign,
    SUM(amount_with_sign) OVER (
        ORDER BY txn_date, txn_id
    ) AS running_balance
FROM txns
ORDER BY txn_date, txn_id;
-- it can also be done using case inside
SUM(
    CASE
        WHEN txn_type = 'deposit'  THEN amount
        WHEN txn_type = 'withdraw' THEN -amount
    END
) OVER (ORDER BY txn_date)

--olx sql ques i first use lead to add next timestamp as a column and
--then i join original timestamp with lead timestamp and use where condn

--find people with raise 3 year consecutive

--method 1
with cte as(
    select *,
    lag(salary) over (partition by user_id order by year desc) as ny_sal,
    lead(salary) over (partition by user_id order by year desc) as py_sal
    from employees
)
select distinct user_id from cte 
where ny_sal>salary and salary>py_sal

--method 2

with cte as(
    select *,
    lag(salary) over (partition by user_id order by year desc) as ny_sal
    from employees
)
select user_id from cte 
where ny_sal>salary
group by user_id 
having count(*)>=2

--Write a solution to report the fraction of players that logged in again on the day after the day they first logged in, 
--rounded to 2 decimal places. In other words, you need to determine the number of players who logged in on the day 
--immediately following their initial login, and divide it by the number of total players.
SELECT ROUND(COUNT(DISTINCT player_id) / (SELECT COUNT(DISTINCT player_id) FROM Activity), 2) as fraction
FROM Activity
WHERE (player_id, DATE_SUB(event_date, INTERVAL 1 DAY))
IN (SELECT player_id, MIN(event_date) AS first_login FROM ACTIVITY GROUP BY player_id)
'''
Input: 
Logs table:
+----+-----+
| id | num |
+----+-----+
| 1  | 1   |
| 2  | 1   |
| 3  | 1   |
| 4  | 2   |
| 5  | 1   |
| 6  | 2   |
| 7  | 2   |
+----+-----+
'''
select distinct a.num as ConsecutiveNums from logs as a,logs as b,logs as c
where a.id=b.id+1 and b.id=c.id+1 and a.num=b.num and b.num=c.num

--https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/
WITH CTE AS(
    SELECT requester_id FROM RequestAccepted
    UNION ALL
    SELECT accepter_id FROM RequestAccepted
)

SELECT requester_id AS id,COUNT(*) AS num
FROM CTE
GROUP BY id
ORDER BY num DESC
LIMIT 1

--https://leetcode.com/problems/customers-who-bought-all-products/
select customer_id from customer
group by customer_id
having count(distinct product_key)=(select count(*) from product)

--https://leetcode.com/problems/investments-in-2016/
--# Write your MySQL query statement below
with cte as(
    select * from insurance 
    group by lat,lon
    having count(*) < 2
)
select round(sum(tiv_2016),2) as tiv_2016 from cte
where tiv_2015 in (select tiv_2015 from insurance group by tiv_2015 having count(tiv_2015)>1)

--https://leetcode.com/problems/market-analysis-i/
--# Write your MySQL query statement below
select u.user_id as buyer_id,u.join_date,count(o.order_id) as orders_in_2019 from users u
left join (select * from orders where year(order_date)=2019) o on u.user_id=o.buyer_id 
group by user_id

--https://leetcode.com/problems/product-price-at-a-given-date/
WITH LatestPrice AS (
    SELECT 
        product_id, 
        new_price, 
        change_date,
        RANK() OVER (PARTITION BY product_id ORDER BY change_date DESC) AS rnk
    FROM products
    WHERE change_date <= '2019-08-16'
)
SELECT 
    p.product_id, 
    COALESCE(lp.new_price, 10) AS price
FROM (SELECT DISTINCT product_id FROM products) p
LEFT JOIN LatestPrice lp 
    ON p.product_id = lp.product_id 
    AND lp.rnk = 1;


SELECT visited_on,
(
    SELECT SUM(amount)
    FROM Customer
    WHERE visited_on BETWEEN DATE_SUB(c.visited_on, INTERVAL 6 DAY)
    AND c.visited_on
) AS amount,
ROUND((  
    SELECT SUM(amount)/7  
    FROM Customer  
    WHERE visited_on BETWEEN DATE_SUB(c.visited_on, INTERVAL 6 DAY)  
    AND c.visited_on  
),2) AS average_amount  
FROM Customer c  
WHERE visited_on >= (  
    SELECT DATE_ADD(MIN(visited_on), INTERVAL 6 DAY)  
    FROM Customer  
)  
GROUP BY visited_on  
ORDER BY visited_on;    

--https://leetcode.com/problems/count-salary-categories/
with cte as(
    select 
case when income<20000 then 'Low Salary'
    when income>=20000 and income<=50000 then 'Average Salary'
    when income>20000 then 'High Salary'
end as category,
coalesce(count(*),0) as accounts_count
from accounts
group by
case when income<20000 then 'Low Salary'
    when income>=20000 and income<=50000 then 'Average Salary'
    when income>20000 then 'High Salary'
end
),
categories as(
    select 'Low Salary' as category
    union
    select 'Average Salary' as category
    union
    select 'High Salary' as category
)
select c.category,coalesce(cte.accounts_count,0) as accounts_count
from categories c
left join cte on cte.category=c.category

--https://leetcode.com/problems/find-students-who-improved/description/
with cte as(
    select student_id,subject,min(exam_date) as min_date,max(exam_date) as max_date
    from scores
    group by student_id,subject
)

select 
c.student_id,
c.subject,
smin.score as first_score,
smax.score as latest_score  
from cte c
inner join scores smin on c.student_id=smin.student_id and c.subject=smin.subject and c.min_date=smin.exam_date
inner join scores smax on c.student_id=smax.student_id and c.subject=smax.subject and c.max_date=smax.exam_date
where smin.score<smax.score
order by c.student_id, c.subject


--important for strings
select *,
case when 
    left(dna_sequence,3)="ATG" then 1 
    else 0 end as has_start,
case when 
    right(dna_sequence,3) in ('TAA', 'TAG', 'TGA') then 1 
    else 0 end as has_stop,
case when
    locate("ATAT",dna_sequence)=0 then 0
    else 1 end as has_atat,
case when
    locate("GGG",dna_sequence)=0 then 0
    else 1 end as has_ggg
from samples

--leetcode.com/problems/analyze-subscription-conversion/
SELECT user_id,
round(avg(case when activity_type='free_trial' then activity_duration else null end),2) as trial_avg_duration,
round(avg(case when activity_type='paid' then activity_duration else null end),2) as paid_avg_duration
FROM UserActivity
WHERE activity_type IN ('free_trial', 'paid')
GROUP BY user_id
HAVING COUNT(DISTINCT activity_type) = 2
ORDER BY user_id

--again this tommorow
SELECT user_id
FROM orders
GROUP BY user_id
HAVING 
    COUNT(DISTINCT CASE 
                      WHEN product_name IN ('coffee','tea') 
                      THEN product_name 
                   END) = 2
    AND COUNT(*) = COUNT(CASE 
                            WHEN product_name IN ('coffee','tea') 
                            THEN 1 
                         END);
    
--# of distinct allowed items = 2
--AND
--total items = allowed items
'''
e.g only coffee satisfy 2nd not first
tea coffee burger will satisfy first not 2nd
'''

SELECT user_id
FROM orders
WHERE item IN ('coffee', 'tea')
GROUP BY user_id
HAVING COUNT(DISTINCT item) = 2;
--ordered both

--https://neetcode.io/problems/sql-customers-bought-a-b-not-c/
SELECT c.customer_id, c.customer_name
FROM customers c
WHERE c.customer_id IN (
    SELECT customer_id FROM orders WHERE product_name = 'A'
)
AND c.customer_id IN (
    SELECT customer_id FROM orders WHERE product_name = 'B'
)
AND c.customer_id NOT IN (
    SELECT customer_id FROM orders WHERE product_name = 'C'
)
ORDER BY c.customer_name;

--my solution
with order_c as(
    select distinct customer_id from orders where product_name='C'
),
order_ab as(
    select customer_id from orders
    where product_name in ('A','B')
    group by customer_id
    having count(distinct product_name) = 2
)
select ab.customer_id,n.customer_name from order_ab ab
left join customers n on n.customer_id=ab.customer_id
left join order_c c on c.customer_id=ab.customer_id
where c.customer_id is null
order by customer_name