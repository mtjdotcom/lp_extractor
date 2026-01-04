# 📊 National Pension PE Holdings: Coverage Report

**Total Funds Tracked:** 94
**Generated:** 2026-01-03
**Status:** Architecture Definition Phase

---

## 📋 Executive Summary: Technical Feasibility

| Tier Level | Description | Parser Strategy | Count |
| :--- | :--- | :--- | :--- |
| **Tier 1** | **Structured & Direct**<br>High-fidelity data (Excel, CSV, Clean PDF tables). | `Native_Table_Parser` | **26** |
| **Tier 2** | **Consultant / Embedded**<br>Data inside Board Books, Consultant Reports (Meketa, StepStone, etc.). | `Meketa`, `Hamilton`, `StepStone`, `Generic` | **59** |
| **Tier 3** | **Aggregated / Opaque**<br>Low granularity; often requires manual "Human-in-the-Loop" review. | `Manual_Review_Flag` | **9** |

---

## 📍 Region 1: Pacific (16 Funds)
*High transparency region due to "Sunshine Laws" in CA, WA, OR.*

| Tier | Fund Name | State | Data Source / Parser Notes |
| :--- | :--- | :--- | :--- |
| **1** | **Alaska Permanent Fund (APFC)** | AK | [cite_start]Dynamic web tables; distinct co-investment data[cite: 59, 68]. |
| **1** | **Alaska Teachers (ATRS)** | AK | [cite_start]Quarterly "Private Equity" PDF separate from APFC[cite: 760]. |
| **1** | **CalPERS** | CA | [cite_start]API-ready Excel downloads; largest US dataset[cite: 75, 80]. |
| **1** | **CalSTRS** | CA | "Private Equity Portfolio Performance" tables. |
| **1** | **Los Angeles Fire & Police (LAFPP)** | CA | Dedicated quarterly PE report (Portfolio Advisors). |
| **1** | **Hawaii ERS** | HI | [cite_start]Distinct "Private Equity Partnerships" PDF[cite: 106]. |
| **1** | **Oregon PERF** | OR | [cite_start]Historical depth back to 1980s[cite: 115]. |
| **1** | **Washington State Inv. Board (WSIB)** | WA | Gold Standard; [cite_start]Hamilton Lane format[cite: 121, 122]. |
| **1** | **Washington State Teachers (WSTRS)** | WA | [cite_start]Distinct "Quarterly Investment Report"[cite: 762]. |
| **2** | Los Angeles County (LACERA) | CA | [cite_start]Board Agendas -> Investments[cite: 87]. |
| **2** | San Francisco Employees (SFERS) | CA | [cite_start]CIO Reports in meeting packets[cite: 93]. |
| **2** | San Diego City (SDCERS) | CA | [cite_start]Meketa / StepStone templates[cite: 100]. |
| **2** | San Jose Federated (FCERS) | CA | Meketa Landscape PDF. |
| **2** | Sacramento County (SCERS) | CA | Alternative Asset Fee Report. |
| **2** | Oregon State Police | OR | [cite_start]Small "Asset Listing" PDF[cite: 762]. |
| **3** | Nevada PERS | NV | [cite_start]Aggregated data; opaque line items[cite: 173]. |

---

## 📍 Region 2: Southwest & Mountain (11 Funds)
*Mixed transparency; requires deep mining of board materials.*

| Tier | Fund Name | State | Data Source / Parser Notes |
| :--- | :--- | :--- | :--- |
| **1** | **Colorado PERA** | CO | [cite_start]Annual/Semi-annual "PE Holdings" PDF[cite: 147]. |
| **1** | **Idaho PERSI** | ID | [cite_start]Clean Hamilton Lane PDF[cite: 156]. |
| **2** | Arizona State Retirement (ASRS) | AZ | [cite_start]NEPC General Consultant Report[cite: 134]. |
| **2** | Arizona State Employees (ASERS) | AZ | [cite_start]Investment Committee PDFs[cite: 760]. |
| **2** | Colorado Board of Ed (CSBE) | CO | [cite_start]Annual Comprehensive Financial Report[cite: 760]. |
| **2** | Montana Board of Inv (MBOI) | MT | [cite_start]Legislative Audit archives[cite: 164]. |
| **2** | New Mexico PERA | NM | [cite_start]Legislative Committee docs (Meketa)[cite: 180]. |
| **2** | New Mexico State Employees (NMERS) | NM | [cite_start]Quarterly Investment Update[cite: 761]. |
| **2** | Wyoming State Treasurer (STO) | WY | [cite_start]RVK Quarterly Reports[cite: 194]. |
| **3** | Utah Retirement Systems (URS) | UT | [cite_start]Data primarily in ACFR[cite: 188]. |
| **3** | Phoenix City (COPERS) | AZ | [cite_start]Monthly updates (often aggregated)[cite: 141]. |

---

## 📍 Region 3: Midwest (19 Funds)
*Strong coverage of Teachers' systems; several "Platinum Standard" feeds.*

| Tier | Fund Name | State | Data Source / Parser Notes |
| :--- | :--- | :--- | :--- |
| **1** | **Illinois Teachers (TRS)** | IL | [cite_start]Breakdown by Corp Finance vs Venture[cite: 202]. |
| **1** | **Chicago Teachers (CTPF)** | IL | [cite_start]"Private Equity Report [Month]"[cite: 208]. |
| **1** | **Indiana INPRS** | IN | [cite_start]"Global Private Equity" tables[cite: 224]. |
| **1** | **Kansas Teachers (KTRS)** | KS | [cite_start]Quarterly "PE Portfolio" PDF[cite: 760]. |
| **1** | **Minnesota SBI** | MN | [cite_start]Platinum Standard; cleanest data in US[cite: 254]. |
| **1** | **Ohio State Teachers (OSTRS)** | OH | [cite_start]Quarterly Investment Report[cite: 761]. |
| **2** | Illinois Board of Ed (ISBE) | IL | [cite_start]Annual Investment Report[cite: 760]. |
| **2** | Iowa IPERS | IA | [cite_start]Investment Board Meeting Materials[cite: 231]. |
| **2** | Kansas PERS (KPERS) | KS | [cite_start]Annual Investment Section[cite: 237]. |
| **2** | Michigan SMRS | MI | [cite_start]State Inv Board packets (PE Division)[cite: 244]. |
| **2** | Minnesota State Colleges (MnSCU) | MN | [cite_start]Annual Report[cite: 760]. |
| **2** | Missouri MOSERS | MO | [cite_start]Annual ACFR[cite: 261]. |
| **2** | Univ of Missouri System | MO | [cite_start]Investment Summary line items[cite: 760]. |
| **2** | Nebraska Inv Council (NIC) | NE | Aon Quarterly Report; [cite_start]Pacing Plans[cite: 268]. |
| **2** | Nebraska State Employees (NSERS) | NE | [cite_start]Annual Report Allocation Table[cite: 760]. |
| **2** | Ohio STRS | OH | [cite_start]Monthly Performance Reports[cite: 282]. |
| **2** | Ohio OPERS | OH | Defined Benefit Fund reports. |
| **2** | Wisconsin SWIB | WI | [cite_start]Retirement Funds Annual Report[cite: 294]. |
| **2** | Wisconsin State Employees (WSERS) | WI | [cite_start]Annual Financial Report[cite: 761]. |

---

## 📍 Region 4: Northeast (14 Funds)
*Heavy reliance on StepStone consultant templates.*

| Tier | Fund Name | State | Data Source / Parser Notes |
| :--- | :--- | :--- | :--- |
| **1** | **MainePERS** | ME | [cite_start]"Private Markets Holdings" PDF[cite: 308]. |
| **1** | **Mass PRIM** | MA | [cite_start]PRIM Board Quarterly Update[cite: 315]. |
| **1** | **Mass Teachers (MSTRS)** | MA | [cite_start]"Private Equity Holdings" Spreadsheet[cite: 760]. |
| **1** | **NY State Common (NYSCRF)** | NY | [cite_start]Annual Asset Listing + Monthly Reports[cite: 337]. |
| **1** | **Pennsylvania PSERS** | PA | [cite_start]Quarterly Public Disclosure[cite: 354]. |
| **2** | Connecticut CRPTF | CT | [cite_start]StepStone template (IAC materials)[cite: 53, 301]. |
| **2** | New Hampshire NHRS | NH | [cite_start]Investment Dashboard[cite: 323]. |
| **2** | New Jersey DOI | NJ | [cite_start]Director's Monthly Reports[cite: 329]. |
| **2** | NYC Retirement Systems | NY | [cite_start]StepStone template (Monthly Review)[cite: 343]. |
| **2** | PA State Employees (SERS) | PA | StepStone "PE Board Update". |
| **2** | Rhode Island SIC | RI | [cite_start]Monthly SIC meeting books[cite: 368]. |
| **2** | Vermont VPIC | VT | [cite_start]RVK Quarterly Reports[cite: 377]. |
| **2** | West Virginia IMB | WV | [cite_start]Participant Plan Reports (Verus)[cite: 384]. |
| **3** | Philadelphia Board | PA | [cite_start]Board Reports (limited detail)[cite: 359]. |

---

## 📍 Region 5: South & Southeast (21 Funds)
*Highest concentration of opaque (Tier 3) funds; strategic focus needed on Tier 1s.*

| Tier | Fund Name | State | Data Source / Parser Notes |
| :--- | :--- | :--- | :--- |
| **1** | **Florida SBA** | FL | [cite_start]Consistent "PE Performance Report"[cite: 417]. |
| **1** | **NC State Employees (NCERS)** | NC | [cite_start]Distinct "PE Performance" PDF[cite: 761]. |
| **1** | **NC Teachers (NCSTRS)** | NC | [cite_start]Separate PE Performance PDF[cite: 761]. |
| **1** | **SC Teachers (SCTRS)** | SC | [cite_start]"Private Equity Summary" PDF[cite: 762]. |
| **1** | **Virginia State Employees (VSERS)** | VA | [cite_start]"Private Equity Portfolio" PDF[cite: 762]. |
| **2** | Arkansas Teachers (ATRS) | AR | [cite_start]Board minutes & Pacing Plans[cite: 399]. |
| **2** | Georgia GSUERS | GA | [cite_start]University Annual Report[cite: 760]. |
| **2** | Kentucky TRS | KY | [cite_start]Quarterly Investment Update[cite: 431]. |
| **2** | Louisiana LASERS | LA | [cite_start]Quarterly Report (SR 175)[cite: 437]. |
| **2** | Maryland MSRPS | MD | [cite_start]Meketa "Redacted" Report[cite: 442]. |
| **2** | Mississippi PERS | MS | [cite_start]Investment Report / ACFR[cite: 449]. |
| **2** | North Carolina Treasurer | NC | [cite_start]Hamilton Lane QIR[cite: 455]. |
| **2** | Oklahoma OTRS | OK | [cite_start]Meketa Private Markets Report[cite: 463]. |
| **2** | South Carolina RSIC | SC | [cite_start]Quarterly Investment Reports[cite: 470]. |
| **2** | Tennessee TCRS | TN | [cite_start]Treasurer's Report (internal mgmt)[cite: 476]. |
| **2** | Tennessee State Employees (TSERS) | TN | [cite_start]Annual Investment Report[cite: 762]. |
| **2** | Texas Teachers (TRS) | TX | [cite_start]Board Meeting Books (Strategic Partnerships)[cite: 483]. |
| **2** | Texas HFRRF (Houston Fire) | TX | [cite_start]Investment Committee Minutes[cite: 489]. |
| **2** | Virginia VRS | VA | [cite_start]Investments Quarterly Report[cite: 498]. |
| **3** | Alabama RSA | AL | Highly opaque; [cite_start]Annual Report only[cite: 391]. |
| **3** | Georgia ERS | GA | [cite_start]Statutory exemptions limit disclosure[cite: 425]. |

---

## 📍 Region 6: Federal & Other (5 Funds)

| Tier | Fund Name | State | Data Source / Parser Notes |
| :--- | :--- | :--- | :--- |
| **1** | **Federal FERS / TSP** | US | [cite_start]"PE Holdings" spreadsheet[cite: 762]. |
| **2** | DC Teachers (DCTRS) | DC | [cite_start]Quarterly Investment Summary[cite: 762]. |
| **2** | DC Retirement Board (DCRB) | DC | [cite_start]Quarterly Private Inv Summary[cite: 413]. |
| **2** | Puerto Rico Teachers (PRTRS) | PR | [cite_start]Annual Report Allocation Table[cite: 762]. |
| **3** | Delaware DPERS | DE | [cite_start]Annual Reports; low quarterly granularity[cite: 408]. |