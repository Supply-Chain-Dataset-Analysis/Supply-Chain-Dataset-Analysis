# Supply Chain Analytics Dashboard
### From Raw Data to Business Insights

---

## Project Name
**Supply Chain Analytics Dashboard**

## Project Idea
This project analyzes the performance of a supply chain dataset of 20,000 products (SKUs) across revenue, inventory, logistics, and quality. Using Python, SQL, and Power BI, it compares suppliers, carriers, and transportation modes, and highlights areas that need attention, such as pending inspections and low-stock items.

**Analysis questions:**
- Which product category generates the most revenue?
- How are stock, production, and sales distributed?
- How do transport modes and carriers compare?
- How do suppliers compare, and what is the inspection status?

## Team Members
- Alaa Mohamed
- Badr Muhammad
- Bassant Ehab
- Roaa Hamdy
- Omar Emad Eldin

## Work Plan
| Step | Phase | Description |
|------|-------|-------------|
| 1 | Kickoff | Define the problem, scope, and analysis questions |
| 2 | Data Cleaning (Python) | Standardize column names and values, derive new columns (24 → 34 columns), keep all 20,000 rows |
| 3 | Database (SQL) | Build a fact table and 6 dimension tables (Product, Supplier, Customer, Location, Logistics, Quality) |
| 4 | Power BI Dashboard | Build the data model, DAX measures, and interactive dashboard |
| 5 | Data Analysis | Analyze revenue, inventory, logistics, suppliers, and quality |
| 6 | Insights, Recommendations & Presentation | Summarize findings, recommend actions, and prepare the presentation |
| 7 | Team Review | Final review of all deliverables |

## Roles & Responsibilities
| Team Member | Role | Responsibility |
|-------------|------|----------------|
| Alaa Mohamed | Data Cleaning | Cleaning and preparing the dataset using Python |
| Bassant Ehab | Database | Designing and building the SQL database (fact and dimension tables) |
| Badr Muhammad | Power BI Dashboard | Building the data model, DAX measures, and dashboard |
| Roaa Hamdy | Data Analysis | Analyzing the data and extracting findings |
| Omar Emad Eldin | Insights & Presentation | Writing insights and recommendations, and preparing the presentation |
| Whole team | Kickoff & Team Review | Project kickoff and final review |

## KPIs
KPIs shown on the Power BI dashboard, grouped by page:

**1. Executive & Revenue Performance**
| KPI | Value |
|-----|-------|
| Total Revenue | 110.1M |
| SKU Count | 20K |
| Avg Price | 50.3 |
| Units Sold | 10M |

**2. Inventory, Production & Logistics**
| KPI | Value |
|-----|-------|
| Total Stock | 997K |
| Avg Total Lead Time (Days) | 36.45 |
| Avg Shipping Cost | 5.5 |
| Avg Mfg Cost | 50.4 |
| Avg Production Volume | 551.8 |

**3. Supplier Performance & Quality**
| KPI | Value |
|-----|-------|
| Avg Defect Rate (%) | 2.49 |
| Pass Rate | 39.6% |
| Pending Inspection Rate | 41% |
| Avg Mfg Lead Time (Days) | 15.46 |

## Instructor
**Eng. Mohamed Ahmed Saad**

## Project Files
Link: https://drive.google.com/drive/folders/1Jz-RWLFss2cJAyNklAXMr6xpY4B8V84T
| File | Description |
|------|-------------|
| `Supply Chain Dataset.csv` | Raw dataset (20,000 rows, 24 columns) |
| `Supply Chain Cleaning.py` | Python script for data cleaning |
| `Supply Chain Dataset Cleaned.csv` | Cleaned dataset (34 columns) |
| `SUPPLY CHAIN.sql` | SQL script for the fact and dimension tables |
| `Supply Chain Dataset Dimensions.xlsx` | Dimension tables (Product, Supplier, Customer, Location, Logistics, Quality) |
| `Supply Chain Analytics Dashboard.pbix` | Power BI dashboard |
| `Supply Chain Analytics Presentation.pdf` | Final project presentation |

## Tools Used
Python · SQL · Power BI (DAX)
