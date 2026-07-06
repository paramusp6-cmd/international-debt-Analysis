import streamlit as st
import pandas as pd
import pyodbc

st.set_page_config(page_title="International Debt Dashboard", layout="wide")
st.title("International Debt Dashboard")

def get_connection():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-NOVH4NN\\SQLEXPRESS;"
        "DATABASE=International_Debt;"
        "Trusted_Connection=yes;"
    )
    return conn

# SQL Connection
conn = get_connection()

queries = {
    "1. Retrieve all distinct country names":
        "SELECT DISTINCT Country_Code FROM Debt_Data;",

    "2. Count total number of countries":
        "SELECT COUNT(DISTINCT Country_Code) AS Total_Countries FROM Debt_Data;",

    "3. Find total number of indicators":
        "SELECT COUNT(DISTINCT Series_Code) AS Total_Indicators FROM Debt_Data;",

    "4. Display first 10 records":
        "SELECT TOP 10 * FROM Debt_Data;",

    "5. Calculate total global debt":
        "SELECT SUM(Value) AS Total_Global_Debt FROM Debt_Data;",

    "6. List all unique indicator names":
    "SELECT DISTINCT Series_Code FROM Debt_Data;",

   "7. Find the number of records for each country":
    "SELECT Country_Code, COUNT(*) AS Total_Records FROM Debt_Data GROUP BY Country_Code ORDER BY Total_Records DESC;",

  "8. Display all records where debt is greater than 1 billion USD":
    "SELECT * FROM Debt_Data WHERE Value > 1000000000;",

  "9. Find the minimum, maximum, and average debt values":
    "SELECT MIN(Value) AS Min_Debt, MAX(Value) AS Max_Debt, AVG(Value) AS Avg_Debt FROM Debt_Data;",

 "10. Count total number of records in the dataset":
   "SELECT COUNT(*) AS Total_Records FROM Debt_Data;",

 "11. Find the total debt for each country":
 "SELECT Country_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Country_Code ORDER BY Total_Debt DESC;",

 "12. Display the top 10 countries with the highest total debt":
 "SELECT TOP 10 Country_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Country_Code ORDER BY Total_Debt DESC;",

 "13. Find the average debt per country":
 "SELECT Country_Code, AVG(Value) AS Average_Debt FROM Debt_Data GROUP BY Country_Code ORDER BY Average_Debt DESC;",

 "14. Calculate total debt for each indicator":
 "SELECT Series_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Series_Code ORDER BY Total_Debt DESC;",

 "15. Identify the indicator contributing the highest total debt":
 "SELECT TOP 1 Series_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Series_Code ORDER BY Total_Debt DESC;",

 "16. Find the country with the lowest total debt":
 "SELECT TOP 1 Country_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Country_Code ORDER BY Total_Debt ASC;",

 "17. Calculate total debt for each country and indicator combination":
 "SELECT Country_Code, Series_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Country_Code, Series_Code ORDER BY Country_Code;",

 "18. Count how many indicators each country has":
 "SELECT Country_Code, COUNT(DISTINCT Series_Code) AS Indicator_Count FROM Debt_Data GROUP BY Country_Code ORDER BY Indicator_Count DESC;",

 "19. Display countries whose total debt is above the global average":
 "SELECT Country_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Country_Code HAVING SUM(Value) > (SELECT AVG(Value) FROM Debt_Data);",

 "20. Rank countries based on total debt (highest to lowest)":
 "SELECT Country_Code, SUM(Value) AS Total_Debt, RANK() OVER (ORDER BY SUM(Value) DESC) AS Country_Rank FROM Debt_Data GROUP BY Country_Code;",

 "21. Find the top 5 indicators contributing most to global debt":
 "SELECT TOP 5 Series_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Series_Code ORDER BY Total_Debt DESC;",

 "22. Calculate percentage contribution of each country to total global debt":
 "SELECT Country_Code, SUM(Value) AS Total_Debt, ROUND((SUM(Value) * 100.0) / (SELECT SUM(Value) FROM Debt_Data), 2) AS Percentage_Contribution FROM Debt_Data GROUP BY Country_Code ORDER BY Percentage_Contribution DESC;",

 "23. Identify the top 3 countries for each indicator based on debt":
 "WITH RankedCountries AS (SELECT Country_Code, Series_Code, SUM(Value) AS Total_Debt, RANK() OVER (PARTITION BY Series_Code ORDER BY SUM(Value) DESC) AS Rank_No FROM Debt_Data GROUP BY Country_Code, Series_Code) SELECT * FROM RankedCountries WHERE Rank_No <= 3;",

 "24. Find the difference between maximum and minimum debt for each country":
 "SELECT Country_Code, MAX(Value) - MIN(Value) AS Debt_Difference FROM Debt_Data GROUP BY Country_Code ORDER BY Debt_Difference DESC;",

 "25. Create a view for the top 10 countries with highest debt":
 "CREATE VIEW Top10_Countries AS SELECT TOP 10 Country_Code, SUM(Value) AS Total_Debt FROM Debt_Data GROUP BY Country_Code ORDER BY Total_Debt DESC;",

 "26. Categorize countries into High Debt, Medium Debt, Low Debt":
 "SELECT Country_Code, SUM(Value) AS Total_Debt, CASE WHEN SUM(Value)>=100000000000 THEN 'High Debt' WHEN SUM(Value)>=10000000000 THEN 'Medium Debt' ELSE 'Low Debt' END AS Debt_Category FROM Debt_Data GROUP BY Country_Code;",

 "27. Use window functions to calculate cumulative debt per country":
 "SELECT Country_Code, Year, Value, SUM(Value) OVER(PARTITION BY Country_Code ORDER BY Year) AS Cumulative_Debt FROM Debt_Data;",

 "28. Find indicators where average debt is higher than overall average debt":
 "SELECT Series_Code, AVG(Value) AS Avg_Debt FROM Debt_Data GROUP BY Series_Code HAVING AVG(Value) > (SELECT AVG(Value) FROM Debt_Data);",

 "29. Identify countries contributing more than 5% of global debt":
 "SELECT Country_Code, SUM(Value) AS Total_Debt, ROUND((SUM(Value)*100.0)/(SELECT SUM(Value) FROM Debt_Data),2) AS Contribution FROM Debt_Data GROUP BY Country_Code HAVING ROUND((SUM(Value)*100.0)/(SELECT SUM(Value) FROM Debt_Data),2) > 5;",

 "30. Find the most dominant indicator (highest contribution) for each country":
 "WITH RankedIndicators AS (SELECT Country_Code, Series_Code, SUM(Value) AS Total_Debt, RANK() OVER(PARTITION BY Country_Code ORDER BY SUM(Value) DESC) AS Rank_No FROM Debt_Data GROUP BY Country_Code, Series_Code) SELECT Country_Code, Series_Code, Total_Debt FROM RankedIndicators WHERE Rank_No = 1;"
}

st.sidebar.header("SQL Analytical Questions")

selected_query = st.sidebar.selectbox(
    "Select a Question",
    list(queries.keys())
)

sql = queries[selected_query]

result = pd.read_sql(sql, conn)

st.subheader(selected_query)

st.dataframe(result)

