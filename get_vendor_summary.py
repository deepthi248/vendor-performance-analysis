import pandas as pd 
import sqlite3 
from IPython.display import display
import logging
import os
import time


# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)
log_path = os.path.join(os.getcwd(), "logs", "create_vendor_summary_table.log")

# Create root logger
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

# Clear old handlers (important in Jupyter or multiple runs)
if logger.hasHandlers():
    logger.handlers.clear()

# ---------- FILE HANDLER ----------
file_handler = logging.FileHandler(log_path, mode="a", delay=False)  # delay=False = open immediately
file_handler.setLevel(logging.DEBUG)
file_formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
file_handler.setFormatter(file_formatter)

# ---------- CONSOLE HANDLER ----------
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
console_handler.setFormatter(console_formatter)

# ---------- ADD HANDLERS ----------
logger.addHandler(file_handler)
logger.addHandler(console_handler)

logging.info("✅ Logging configured for console + file")




# Helper to ingest into DB
def ingest_db(df, table_name, conn):
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    logging.info(f"Table {table_name} created/updated successfully")

# Function to get the summary table
def create_vendor_performance_summary(conn):
    logging.info("I am inside the summary creation function")
    vendor_performance_summary_query  = """
        WITH vendor_freight_summary AS (
          SELECT 
            VendorNumber, 
            VendorName, 
            SUM(shipping_cost) AS total_shipping_cost 
          FROM vendor_invoice 
          GROUP BY VendorNumber, VendorName
        ), 
        purchase_summary AS (
          SELECT  
            VendorNumber, 
            VendorName, 
            Brand, 
            Description,
            SUM(Dollars) AS total_purchasing_price, 
            SUM(Quantity) AS total_quantity_purchased
          FROM purchases 
          GROUP BY VendorNumber, VendorName, Brand
        ), 
        sales_summary AS (
          SELECT 
            VendorNo AS VendorNumber, 
            VendorName, 
            Brand, 
            SUM(Volume) as total_volume,
            SUM(SalesDollars) AS total_selling_price, 
            SUM(SalesQuantity) AS total_quantity_sold,
            SUM(ExciseTax) AS total_excise_tax
          FROM sales 
          GROUP BY VendorNumber, VendorName, Brand
        ),
        combined_data AS (
        SELECT 
          p.Brand,
          p.VendorNumber,
          TRIM(p.VendorName)   AS VendorName, 
          p.Description,
          COALESCE(s.total_volume, 0) AS total_volume,
          p.total_purchasing_price,
          COALESCE(s.total_selling_price,0) AS total_selling_price,
          (COALESCE(s.total_selling_price, 0) - p.total_purchasing_price) AS gross_profit,
          COALESCE(
            ROUND(((COALESCE(s.total_selling_price, 0) - p.total_purchasing_price)) /
            NULLIF(COALESCE(s.total_selling_price, 0), 0) * 100, 2),
            0
          ) AS profit_margin,
          (COALESCE(s.total_selling_price, 0) - p.total_purchasing_price - COALESCE(vf.total_shipping_cost, 0)) AS net_profit,
          p.total_quantity_purchased,
          COALESCE(s.total_quantity_sold, 0) AS total_quantity_sold,
          (p.total_quantity_purchased - COALESCE(s.total_quantity_sold, 0)) AS unsold_units,
          COALESCE(s.total_excise_tax, 0) AS total_excise_tax
        FROM purchase_summary p 
        LEFT JOIN sales_summary s 
          ON s.VendorNumber = p.VendorNumber 
         AND s.Brand = p.Brand 
         AND s.VendorName = p.VendorName
        LEFT JOIN vendor_freight_summary vf 
          ON vf.VendorNumber = p.VendorNumber 
         AND vf.VendorName = p.VendorName
        )
        select *,
        CASE
        WHEN gross_profit < 0 OR net_profit < 0 THEN 'Loss-Making'
        WHEN profit_margin BETWEEN 0 AND 10 THEN 'Low-Margin'
        ELSE 'Profitable'
        END AS vendor_category
        from combined_data 
        ORDER BY net_profit DESC;
    """ 
   
    start_summary_query_execution = time.time()
    logging.info('-----------table creation execution begins-----------') 
    vendor_performance_summary = pd.read_sql(vendor_performance_summary_query, conn)
    end_summary_query_execution = time.time()
    time_taken_to_Execute_query = (end_summary_query_execution - start_summary_query_execution) / 60  # minutes
    logging.info('-----------table execution complete-----------')
    logging.info(f'total time taken for summary table query execution is {time_taken_to_Execute_query:.2f} minutes')
    return vendor_performance_summary

def load_vendor_summary_data():
    conn = sqlite3.connect('inventory.db')
    logging.info(f'----------- made db connection {conn} -----------')

    start_ingestion_time = time.time()
    logging.info(f'----------- summary data ingestion begin at {start_ingestion_time} -----------')
    
    logging.info('------ data table creation begins ----------')
    vendor_summary_df = create_vendor_performance_summary(conn)
    logging.info('------ data table creation done ----------')
    logging.info(f"\n{vendor_summary_df.head()}")  # log sample data
    
    logging.info('------ data ingestion into the db begins ----------')
    ingest_db(vendor_summary_df, 'vendor_performance_summary', conn)
    logging.info('------ data ingestion completed into db ----------')
    conn.close()
    return vendor_summary_df

if __name__ == "__main__":
    try:
        df = load_vendor_summary_data()
        print("✅ Vendor performance summary created successfully")
        print(df.head())
    finally:
        logging.shutdown()