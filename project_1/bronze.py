# Databricks notebook source
# MAGIC %sql
# MAGIC USE CATALOG workspace;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Gross Profit` TO Gross_Profit;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Operating Expense` TO Operating_Expense;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Interest Expense` TO Interest_Expense;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Tax Expense` TO Tax_Expense;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Net Income` TO Net_Income;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Total Assets` TO Total_Assets;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Total Liabilities` TO Total_Liabilities;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Total Equity` TO Total_Equity;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Cash Flow Operations` TO Cash_Flow_Operations;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Cash Flow Investing` TO Cash_Flow_Investing;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Cash Flow Financing` TO Cash_Flow_Financing;
# MAGIC
# MAGIC ALTER TABLE default.modified_financial_reporting_5000_v_2
# MAGIC RENAME COLUMN `Net Change in Cash` TO Net_Change_in_Cash;
# MAGIC

# COMMAND ----------

df_bronze= spark.read.table("modified_financial_reporting_5000_v_2")

# COMMAND ----------

df_bronze.write.format("delta").mode("overwrite").saveAsTable("finance_bronze")