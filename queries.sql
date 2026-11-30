-- Table name sales; SQLite-compatible
SELECT SUM(Sales) total_sales, SUM(Profit) total_profit, AVG(Sales) avg_sales_per_line, 100.0*SUM(Profit)/NULLIF(SUM(Sales),0) profit_margin_pct FROM sales;
SELECT strftime('%Y-%m',Order_Date) month,SUM(Sales) sales FROM sales GROUP BY month ORDER BY month;
SELECT Category,SUM(Sales) sales,SUM(Profit) profit FROM sales GROUP BY Category ORDER BY sales DESC;
SELECT Region,SUM(Sales) sales,SUM(Profit) profit FROM sales GROUP BY Region ORDER BY profit DESC;
SELECT Product,SUM(Sales) sales,SUM(Profit) profit FROM sales GROUP BY Product ORDER BY sales DESC LIMIT 10;
SELECT Customer_ID,SUM(Sales) customer_sales,COUNT(*) order_lines FROM sales GROUP BY Customer_ID ORDER BY customer_sales DESC LIMIT 10;
SELECT Discount,COUNT(*) lines,AVG(Profit) avg_profit,SUM(Sales) sales FROM sales GROUP BY Discount ORDER BY Discount;
