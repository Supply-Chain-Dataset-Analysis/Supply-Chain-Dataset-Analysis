USE master;
GO

IF DB_ID('SupplyChainDB') IS NOT NULL
BEGIN
    ALTER DATABASE SupplyChainDB SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE SupplyChainDB;
END
GO

CREATE DATABASE SupplyChainDB;
GO

USE SupplyChainDB;
GO

CREATE TABLE dim_products (
    sku VARCHAR(100) PRIMARY KEY,
    product_type VARCHAR(100),
    price DECIMAL(10, 2)
);

CREATE TABLE dim_suppliers (
    supplier_name VARCHAR(150) PRIMARY KEY
);

CREATE TABLE dim_locations (
    location VARCHAR(150) PRIMARY KEY
);

CREATE TABLE dim_shipping (
    shipping_carriers VARCHAR(150) PRIMARY KEY,
    transportation_modes VARCHAR(100),
    routes VARCHAR(150)
);

CREATE TABLE dim_customers (
    customer_demographics VARCHAR(150) PRIMARY KEY
);

CREATE TABLE dim_inspection (
    inspection_results VARCHAR(100) PRIMARY KEY
);

CREATE TABLE fact_supply_chain (
    fact_id INT IDENTITY(1,1) PRIMARY KEY,
    sku VARCHAR(100) REFERENCES dim_products(sku),
    supplier_name VARCHAR(150) REFERENCES dim_suppliers(supplier_name),
    location VARCHAR(150) REFERENCES dim_locations(location),
    shipping_carriers VARCHAR(150) REFERENCES dim_shipping(shipping_carriers),
    customer_demographics VARCHAR(150) REFERENCES dim_customers(customer_demographics),
    inspection_results VARCHAR(100) REFERENCES dim_inspection(inspection_results),
    manufacturing_costs DECIMAL(12, 2),
    defect_rates DECIMAL(10, 4),
    units_sold INT,
    revenue DECIMAL(14, 2),
    total_costs DECIMAL(14, 2)
);