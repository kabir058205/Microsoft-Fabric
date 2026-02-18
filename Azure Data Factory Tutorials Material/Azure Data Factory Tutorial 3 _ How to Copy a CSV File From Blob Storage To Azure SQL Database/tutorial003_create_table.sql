CREATE SCHEMA [tutorial003_sink];
GO

CREATE TABLE [tutorial003_sink].[azure] (
[NAME] [NVARCHAR](1000),
[TYPE] [NVARCHAR](1000),
[LOCATION] [NVARCHAR](1000)
);
GO

select *
from [tutorial003_sink].[azure]