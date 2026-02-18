-- REPLACE [atadft-adf-demo] WITH YOUR DATA FACTORY'S NAME
CREATE USER [atadft-adf-demo] FROM EXTERNAL PROVIDER;

-- REPLACE [atadft-adf-demo] WITH YOUR DATA FACTORY'S NAME
ALTER ROLE db_owner ADD MEMBER [atadft-adf-demo];