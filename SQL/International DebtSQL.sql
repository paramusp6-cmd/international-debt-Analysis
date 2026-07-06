CREATE DATABASE International_Debt;
GO

USE International_Debt;
GO

CREATE TABLE Countries(
    Country_Code VARCHAR(10) PRIMARY KEY,
    Country_Name VARCHAR(150),
    Income_Group VARCHAR(100),
    Region VARCHAR(150),
    Lending_Category VARCHAR(100)
);

CREATE TABLE Indicators(
    Series_Code VARCHAR(100) PRIMARY KEY,
    Series_Name NVARCHAR(MAX)
);

CREATE TABLE Debt_Data(
    Debt_ID INT IDENTITY(1,1) PRIMARY KEY,
    Country_Code VARCHAR(10),
    Series_Code VARCHAR(100),
    Year INT,
    Value FLOAT,

    FOREIGN KEY (Country_Code)
        REFERENCES Countries(Country_Code),

    FOREIGN KEY (Series_Code)
        REFERENCES Indicators(Series_Code)
);

SELECT TOP 10 * FROM Countries;

SELECT TOP 10 * FROM Indicators;

SELECT TOP 10 * FROM Debt_Data;

SELECT COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Countries';

SELECT COUNT(*) AS Total_Rows
FROM Debt_Data;

select count(*) FROM Countries;
select count(*) FROM Indicators;


SELECT COLUMN_NAME, DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'international_debt';


SELECT *
FROM Debt_Data d
JOIN Countries c
    ON d.Country_Code = c.Country_Code
JOIN Indicators i
    ON d.Series_Code = i.Series_Code;

SELECT Country_Name
FROM Countries;

SELECT COUNT(*) AS Total_Countries
FROM Countries;

SELECT COUNT(*) AS Total_Indicators
FROM Indicators;