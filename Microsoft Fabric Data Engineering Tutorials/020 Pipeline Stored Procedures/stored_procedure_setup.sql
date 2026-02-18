--CREATE SCHEMA
CREATE SCHEMA [fabric_de_series_020];
GO

--CREATE TABLE
CREATE TABLE [fabric_de_series_020].[table1]
(
   col1 VARCHAR(4000) NOT NULL,
   col2 INT NOT NULL
)
GO

--CREATE STORED PROCEDURE 1
CREATE PROC [fabric_de_series_020].[storedproc1]
@param1 VARCHAR(4000),
@param2 INT
AS
BEGIN
INSERT INTO [fabric_de_series_020].[table1]
SELECT @param1, @param2
END
GO


--CREATE STORED PROCEDURE 2
CREATE PROC [fabric_de_series_020].[storedproc2]
@param1 VARCHAR(4000),
@param2 INT
AS
BEGIN
SELECT @param1 AS param1_value, @param2 AS param2_value, getdate() AS timestamp
END
GO