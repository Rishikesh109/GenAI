# Databricks notebook source
#1️⃣ Revenue Trend
df = spark.table("gold_pnl").orderBy("year")
display(df.select("company", "year", "revenue"))


# COMMAND ----------


#2️⃣ Revenue vs COGS vs Gross Profit
df = spark.table("gold_pnl").orderBy("year")
display(df.select("company", "year", "revenue", "cogs", "gross_profit"))



# COMMAND ----------

#3️⃣ YoY Revenue Growth (%)
df = spark.table("gold_pnl").orderBy("year")
display(df.select("company", "year", "revenue_yoy_pct"))


# COMMAND ----------

#4️⃣ Profit Breakdown
df = spark.table("gold_pnl").orderBy("year")
display(df.select("company", "year", "gross_profit", "operating_income", "net_income"))


# COMMAND ----------

#5️⃣ Margins Over Time

df = spark.table("gold_kpi").orderBy("year")
display(df.select("company", "year", "gross_margin", "operating_margin", "net_margin"))


# COMMAND ----------

#6️⃣ Rolling Margins
df = spark.table("gold_kpi").orderBy("year")
display(df.select("company", "year", "gross_margin_rolling3", "net_margin_rolling3"))


# COMMAND ----------

#7️⃣ ROA & ROE Over Time

df = spark.table("gold_kpi").orderBy("year")
display(df.select("company", "year", "roa", "roe"))


# COMMAND ----------

#8️⃣ KPI Table (to use Counter visualizations on dashboard)

df = spark.table("gold_kpi").orderBy("year")
display(df.select("company","year","roa","roe"))


# COMMAND ----------

#9️⃣ Assets vs Liabilities vs Equity

df = spark.table("gold_balance_sheet").orderBy("year")
display(df.select("company","year","total_assets","total_liabilities","total_equity"))


# COMMAND ----------

#🔟 Working Capital Trend

df = spark.table("gold_balance_sheet").orderBy("year")
display(df.select("company","year","working_capital"))


# COMMAND ----------

#1️⃣1️⃣ Δ Assets / Liabilities / Equity

df = spark.table("gold_balance_sheet").orderBy("year")
display(df.select("company","year","delta_assets","delta_liabilities","delta_equity"))


# COMMAND ----------

#1️⃣2️⃣ Operating / Investing / Financing Cash Flow

df = spark.table("gold_cashflow").orderBy("year")
display(df.select("company","year",
                  "cash_flow_operations","cash_flow_investing","cash_flow_financing"))


# COMMAND ----------

#1️⃣3️⃣ Free Cash Flow

df = spark.table("gold_cashflow").orderBy("year")
display(df.select("company","year","free_cash_flow"))


# COMMAND ----------

#1️⃣4️⃣ Net Change in Cash

df = spark.table("gold_cashflow").orderBy("year")
display(df.select("company","year","net_change_in_cash"))


# COMMAND ----------

#1️⃣5️⃣ Completeness (%)

df = spark.table("gold_completeness").orderBy("year")
display(df.select("company","year","completeness_pct"))


# COMMAND ----------

#1️⃣6️⃣ Missing Years

df = spark.table("gold_missing_years")
display(df)


# COMMAND ----------

df = spark.table("gold_balance_sheet")
display(df)
