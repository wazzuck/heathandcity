/**
 * ============================================================================
 * FILE: demo/data.js
 * ============================================================================
 *
 * PURPOSE:
 * Curated British professional practice dataset for the Heath & City Private
 * Triage Server demonstration (/demo/). Contains:
 * 1. Exact 10 practice categories matching "A typical morning, on one screen"
 *    on the main page.
 * 2. 250 domain terms and acronyms (25 per practice type).
 * 3. 10 synthetic demonstration emails using .example domains.
 * 4. Preloaded triage result rendered immediately on initial page load.
 *
 * WHAT THIS FILE IS NOT FOR:
 * - Contains zero real client, patient, or personal records.
 * - Contains zero credentials or external service references.
 *
 * INVARIANTS:
 * 1. Every category string matches js/config.js tab labels verbatim.
 * 2. Every email address uses the reserved .example top-level domain.
 * 3. Every comment wraps at or below 80 columns in British English.
 * ============================================================================
 */

(function () {
  "use strict";

  const CATEGORIES = [
    "Barristers & KCs",
    "Family Offices",
    "Surgeons & Consultants",
    "Estate Agents",
    "Insurance Brokers",
    "Stockbrokers & Wealth",
    "Accountants & Tax",
    "IT & Software Support",
    "Authors, Composers & Talent",
    "Art Galleries & Fine Art",
  ];

  // 250 authentic UK practice terms (25 per category).
  const GLOSSARY = [
    // --- 1. Barristers & KCs (25) ---
    { term: "Skeleton Argument", category: "Barristers & KCs", definition: "Written summary of legal arguments filed ahead of a hearing." },
    { term: "Disclosure Bundle", category: "Barristers & KCs", definition: "Indexed collection of relevant documents disclosed for court." },
    { term: "Brief Fee", category: "Barristers & KCs", definition: "Agreed counsel fee covering preparation and day one of trial." },
    { term: "Refresher", category: "Barristers & KCs", definition: "Daily fee payable for each subsequent hearing day after day one." },
    { term: "BSB (Bar Standards Board)", category: "Barristers & KCs", definition: "Independent regulator for barristers in England and Wales." },
    { term: "LPP (Legal Professional Privilege)", category: "Barristers & KCs", definition: "Protection shielding confidential lawyer-client communications." },
    { term: "PTR (Pre-Trial Review)", category: "Barristers & KCs", definition: "Hearing confirming trial readiness, timetable and live issues." },
    { term: "CMC (Case Management Conference)", category: "Barristers & KCs", definition: "Procedural hearing setting court directions and deadlines." },
    { term: "CPR (Civil Procedure Rules)", category: "Barristers & KCs", definition: "Procedural rules governing civil litigation in England and Wales." },
    { term: "Chronology", category: "Barristers & KCs", definition: "Agreed dated sequence of key factual events for the judge." },
    { term: "Scott Schedule", category: "Barristers & KCs", definition: "Tabular schedule listing disputed items, replies and amounts." },
    { term: "Without Prejudice", category: "Barristers & KCs", definition: "Settlement discussions generally inadmissible at trial." },
    { term: "Tomlin Order", category: "Barristers & KCs", definition: "Consent order staying proceedings on confidential agreed terms." },
    { term: "Part 36 Offer", category: "Barristers & KCs", definition: "Formal settlement offer carrying defined costs consequences." },
    { term: "CFA (Conditional Fee Agreement)", category: "Barristers & KCs", definition: "Fee arrangement linking payment in part to case outcome." },
    { term: "ATE (After the Event Insurance)", category: "Barristers & KCs", definition: "Policy covering adverse costs risk once a dispute has arisen." },
    { term: "Authorities Bundle", category: "Barristers & KCs", definition: "Compiled statutes and case law cited during submissions." },
    { term: "List of Issues", category: "Barristers & KCs", definition: "Concise agreed register of questions the court must decide." },
    { term: "Witness Statement", category: "Barristers & KCs", definition: "Signed factual account verified by a statement of truth." },
    { term: "Particulars of Claim", category: "Barristers & KCs", definition: "Formal pleading setting out the facts and remedies sought." },
    { term: "Defence and Counterclaim", category: "Barristers & KCs", definition: "Responding pleading answering allegations and raising claims." },
    { term: "Costs Budget (Precedent H)", category: "Barristers & KCs", definition: "Estimated litigation expenditure schedule filed with the court." },
    { term: "Wasted Costs Order", category: "Barristers & KCs", definition: "Order requiring a representative to pay improperly caused costs." },
    { term: "Redaction Log", category: "Barristers & KCs", definition: "Record justifying text masked for privilege or data protection." },
    { term: "Public Access (Direct Access)", category: "Barristers & KCs", definition: "Instruction of authorised counsel without an instructing solicitor." },

    // --- 2. Family Offices (25) ---
    { term: "Capital Call", category: "Family Offices", definition: "Formal demand for committed private fund investment capital." },
    { term: "Custodian Statement", category: "Family Offices", definition: "Asset-holding report issued by a private bank or depositary." },
    { term: "Distribution Notice", category: "Family Offices", definition: "Advice detailing cash or specie returned by a fund or trust." },
    { term: "NAV (Net Asset Value)", category: "Family Offices", definition: "Total fund or portfolio assets less liabilities at valuation." },
    { term: "LP (Limited Partner)", category: "Family Offices", definition: "Passive investor committing capital to a private partnership." },
    { term: "GP (General Partner)", category: "Family Offices", definition: "Managing partner directing investments and fund operations." },
    { term: "K-1 / UK Tax Voucher", category: "Family Offices", definition: "Annual investor statement allocating taxable fund income." },
    { term: "Deed of Appointment", category: "Family Offices", definition: "Trust instrument exercising powers to benefit beneficiaries." },
    { term: "Letter of Wishes", category: "Family Offices", definition: "Non-binding guidance from a settlor to family trustees." },
    { term: "Settlor", category: "Family Offices", definition: "Individual who creates a trust and transfers assets into it." },
    { term: "Protector", category: "Family Offices", definition: "Independent appointee overseeing key trustee decisions." },
    { term: "PEP (Politically Exposed Person)", category: "Family Offices", definition: "Individual subject to enhanced due diligence controls." },
    { term: "UBO (Ultimate Beneficial Owner)", category: "Family Offices", definition: "Natural person ultimately owning or controlling an entity." },
    { term: "Co-Investment Rights", category: "Family Offices", definition: "Option to invest directly alongside a lead private equity fund." },
    { term: "Carried Interest", category: "Family Offices", definition: "Performance share earned by a fund manager above a hurdle rate." },
    { term: "TVPI (Total Value to Paid-In)", category: "Family Offices", definition: "Multiple comparing realised and residual value to cash invested." },
    { term: "DPI (Distributions to Paid-In)", category: "Family Offices", definition: "Ratio measuring cash actually returned against capital called." },
    { term: "IRR (Internal Rate of Return)", category: "Family Offices", definition: "Annualised cash-flow-weighted return measure for investments." },
    { term: "Drawdown Schedule", category: "Family Offices", definition: "Forecast timetable for funding future private commitments." },
    { term: "Side Letter", category: "Family Offices", definition: "Bespoke contractual terms agreed with an individual investor." },
    { term: "Waterfall Schedule", category: "Family Offices", definition: "Rules governing priority of profit distributions in a fund." },
    { term: "PIC (Personal Investment Company)", category: "Family Offices", definition: "Corporate wrapper holding family investments for succession." },
    { term: "Fiduciary Duty", category: "Family Offices", definition: "Strict legal obligation to act in beneficiaries' best interests." },
    { term: "Asset Allocation Mandate", category: "Family Offices", definition: "Approved target weightings and risk limits across asset classes." },
    { term: "FX Hedge Roll", category: "Family Offices", definition: "Renewal of a forward contract managing currency exposure." },

    // --- 3. Surgeons & Consultants (25) ---
    { term: "Medico-Legal Chronology", category: "Surgeons & Consultants", definition: "Dated clinical timeline extracted from patient record bundles." },
    { term: "Caldicott Principles", category: "Surgeons & Consultants", definition: "UK governance framework safeguarding confidential patient data." },
    { term: "DSPT", category: "Surgeons & Consultants", definition: "NHS Data Security and Protection Toolkit compliance return." },
    { term: "Pre-Authorisation Code", category: "Surgeons & Consultants", definition: "Private medical insurer approval code for planned treatment." },
    { term: "Part 35 Report", category: "Surgeons & Consultants", definition: "Independent expert witness report prepared for the civil courts." },
    { term: "OPCS-4 Code", category: "Surgeons & Consultants", definition: "UK clinical procedure classification code used in billing." },
    { term: "CCSD Code", category: "Surgeons & Consultants", definition: "Private sector clinical coding standard for surgical procedures." },
    { term: "GMC (General Medical Council)", category: "Surgeons & Consultants", definition: "Statutory regulator maintaining the UK medical register." },
    { term: "CQC (Care Quality Commission)", category: "Surgeons & Consultants", definition: "Independent regulator of health and care services in England." },
    { term: "MDT (Multidisciplinary Team)", category: "Surgeons & Consultants", definition: "Specialist clinical meeting reviewing complex patient cases." },
    { term: "Clinic Letter", category: "Surgeons & Consultants", definition: "Formal consultation summary sent to a GP or referring clinician." },
    { term: "Referral Letter", category: "Surgeons & Consultants", definition: "Written request transferring patient assessment to a specialist." },
    { term: "Discharge Summary", category: "Surgeons & Consultants", definition: "Clinical record issued on completion of inpatient care." },
    { term: "Consent Form 1", category: "Surgeons & Consultants", definition: "Signed record of informed consent for competent adult treatment." },
    { term: "Theatre List", category: "Surgeons & Consultants", definition: "Scheduled sequence of surgical procedures and staffing." },
    { term: "Shortfall Invoice", category: "Surgeons & Consultants", definition: "Balance billed when insurer payout is below agreed fee." },
    { term: "Fee-Assured Consultant", category: "Surgeons & Consultants", definition: "Specialist accepting insurer published fee schedules in full." },
    { term: "Joint Statement", category: "Surgeons & Consultants", definition: "Agreed record of expert areas of consensus and disagreement." },
    { term: "Condition and Prognosis", category: "Surgeons & Consultants", definition: "Expert opinion detailing current injury status and outlook." },
    { term: "GP Summary Care Record", category: "Surgeons & Consultants", definition: "Core medical history covering medications and allergies." },
    { term: "MRI / CT Imaging Report", category: "Surgeons & Consultants", definition: "Radiologist interpretation of diagnostic scan findings." },
    { term: "Dictation Transcript", category: "Surgeons & Consultants", definition: "Typed text converted from a consultant's voice note." },
    { term: "DPIA", category: "Surgeons & Consultants", definition: "Data Protection Impact Assessment evaluating privacy risks." },
    { term: "Indemnity Certificate", category: "Surgeons & Consultants", definition: "Proof of clinical negligence cover required for practising." },
    { term: "Practising Privileges", category: "Surgeons & Consultants", definition: "Hospital permission allowing a consultant to treat patients." },

    // --- 4. Estate Agents (25) ---
    { term: "AML / Source of Funds", category: "Estate Agents", definition: "Anti-money laundering checks verifying buyer cash origin." },
    { term: "CP12", category: "Estate Agents", definition: "Annual statutory landlord gas safety inspection certificate." },
    { term: "EICR", category: "Estate Agents", definition: "Five-yearly Electrical Installation Condition Report." },
    { term: "Memorandum of Sale", category: "Estate Agents", definition: "Formal summary sent to solicitors once an offer is agreed." },
    { term: "EPC (Energy Performance Certificate)", category: "Estate Agents", definition: "Official rating of a property's energy efficiency." },
    { term: "STC (Subject to Contract)", category: "Estate Agents", definition: "Offer accepted in principle before binding exchange." },
    { term: "Exchange of Contracts", category: "Estate Agents", definition: "Point at which a property sale becomes legally binding." },
    { term: "Completion Statement", category: "Estate Agents", definition: "Final financial breakdown issued for completion day funds." },
    { term: "Chain Progression", category: "Estate Agents", definition: "Tracking linked sales and purchases toward simultaneous exchange." },
    { term: "TA6 Property Information Form", category: "Estate Agents", definition: "Standard vendor questionnaire covering boundaries and disputes." },
    { term: "TA10 Fittings and Contents", category: "Estate Agents", definition: "Schedule specifying fixtures included in the agreed sale." },
    { term: "Local Authority Search", category: "Estate Agents", definition: "Council check revealing planning rules, roads and charges." },
    { term: "Title Register", category: "Estate Agents", definition: "Land Registry record proving ownership, price and charges." },
    { term: "Leasehold Pack (LPE1)", category: "Estate Agents", definition: "Managing agent pack covering service charges and reserves." },
    { term: "Ground Rent", category: "Estate Agents", definition: "Annual rent reserved under a leasehold agreement." },
    { term: "Section 20 Notice", category: "Estate Agents", definition: "Statutory consultation for major leasehold works above threshold." },
    { term: "AST (Assured Shorthold Tenancy)", category: "Estate Agents", definition: "Standard residential letting contract in England." },
    { term: "Deposit Protection Certificate", category: "Estate Agents", definition: "Proof a tenant deposit is lodged in a statutory scheme." },
    { term: "Right to Rent Check", category: "Estate Agents", definition: "Legal verification of a tenant's immigration status." },
    { term: "Inventory Check-In", category: "Estate Agents", definition: "Independent schedule recording condition at tenancy start." },
    { term: "Break Clause", category: "Estate Agents", definition: "Term permitting early termination of a lease on notice." },
    { term: "RICS Red Book Valuation", category: "Estate Agents", definition: "Formal property valuation compliant with RICS standards." },
    { term: "Sole Agency Agreement", category: "Estate Agents", definition: "Instruction appointing one agent for an agreed exclusive term." },
    { term: "Heads of Terms", category: "Estate Agents", definition: "Non-binding summary of core commercial lease terms." },
    { term: "Dilapidations Schedule", category: "Estate Agents", definition: "List of disrepair items required at commercial lease expiry." },

    // --- 5. Insurance Brokers (25) ---
    { term: "PPW (Premium Payment Warranty)", category: "Insurance Brokers", definition: "Strict condition requiring premium payment within set days." },
    { term: "Subjectivity", category: "Insurance Brokers", definition: "Condition that must be satisfied before full cover binds." },
    { term: "MTA (Mid-Term Adjustment)", category: "Insurance Brokers", definition: "Policy amendment processed during an active cover period." },
    { term: "Statement of Fact", category: "Insurance Brokers", definition: "Record of material facts relied upon by an insurer." },
    { term: "MRC (Market Reform Contract)", category: "Insurance Brokers", definition: "Standardised London market placing slip documentation." },
    { term: "BOR (Broker of Record)", category: "Insurance Brokers", definition: "Client letter transferring policy servicing to a new broker." },
    { term: "FNOL (First Notice of Loss)", category: "Insurance Brokers", definition: "Initial formal report notifying insurers of a potential claim." },
    { term: "Bordereau", category: "Insurance Brokers", definition: "Periodic spreadsheet reporting risks, premiums or claims." },
    { term: "Leading Syndicate", category: "Insurance Brokers", definition: "Primary underwriter setting wording and pricing terms." },
    { term: "Written Line", category: "Insurance Brokers", definition: "Percentage share an underwriter offers to accept on a slip." },
    { term: "Signed Line", category: "Insurance Brokers", definition: "Final adjusted percentage share binding on an insurer." },
    { term: "Coverholder", category: "Insurance Brokers", definition: "Firm granted delegated authority to bind risks for insurers." },
    { term: "Binding Authority", category: "Insurance Brokers", definition: "Contract enabling a coverholder to underwrite within limits." },
    { term: "Slip Scratch", category: "Insurance Brokers", definition: "Underwriter's stamp and initials confirming line acceptance." },
    { term: "Loss Run", category: "Insurance Brokers", definition: "Historical summary of paid and reserved claims on a policy." },
    { term: "Excess / Deductible", category: "Insurance Brokers", definition: "Amount borne by the insured before insurer payout begins." },
    { term: "Indemnity Period", category: "Insurance Brokers", definition: "Maximum duration business interruption losses are covered." },
    { term: "Average Clause", category: "Insurance Brokers", definition: "Term reducing payout proportionately if sum insured is low." },
    { term: "Reinstatement Valuation", category: "Insurance Brokers", definition: "Surveyed cost to rebuild a property including fees and VAT." },
    { term: "IPT (Insurance Premium Tax)", category: "Insurance Brokers", definition: "UK tax charged on most general insurance premiums." },
    { term: "TOBA (Terms of Business)", category: "Insurance Brokers", definition: "Agreement defining broker-client duties, fees and handling." },
    { term: "LMA3100", category: "Insurance Brokers", definition: "Standard sanctions limitation and exclusion clause." },
    { term: "Aggregate Limit", category: "Insurance Brokers", definition: "Maximum total payable across all claims in one policy year." },
    { term: "Claims-Made Basis", category: "Insurance Brokers", definition: "Cover triggered when a claim is first made and notified." },
    { term: "Losses Occurring Basis", category: "Insurance Brokers", definition: "Cover triggered when damage occurs during the policy term." },

    // --- 6. Stockbrokers & Wealth (25) ---
    { term: "Contract Note", category: "Stockbrokers & Wealth", definition: "Official trade confirmation detailing price, fees and stamp duty." },
    { term: "Corporate Action", category: "Stockbrokers & Wealth", definition: "Issuer event such as a dividend, rights issue or tender offer." },
    { term: "CREST Settlement", category: "Stockbrokers & Wealth", definition: "Euroclear UK electronic settlement system for securities." },
    { term: "T+1 Settlement", category: "Stockbrokers & Wealth", definition: "Trade settlement occurring one business day after execution." },
    { term: "ISIN", category: "Stockbrokers & Wealth", definition: "Twelve-character international identifier for a security." },
    { term: "SEDOL", category: "Stockbrokers & Wealth", definition: "Seven-character UK and Ireland security identifier code." },
    { term: "LEI (Legal Entity Identifier)", category: "Stockbrokers & Wealth", definition: "Global twenty-character code identifying legal market parties." },
    { term: "MiFID II", category: "Stockbrokers & Wealth", definition: "Regulatory regime governing investment advice and reporting." },
    { term: "Suitability Report", category: "Stockbrokers & Wealth", definition: "Written record explaining why a recommendation fits a client." },
    { term: "Ex-Dividend Date", category: "Stockbrokers & Wealth", definition: "Cut-off date after which new buyers miss the next dividend." },
    { term: "Record Date", category: "Stockbrokers & Wealth", definition: "Date used to determine shareholders entitled to a distribution." },
    { term: "Voluntary Tender Offer", category: "Stockbrokers & Wealth", definition: "Optional corporate offer to buy back shares at a set price." },
    { term: "Rights Issue", category: "Stockbrokers & Wealth", definition: "Offer allowing existing holders to subscribe for new shares." },
    { term: "SDRT (Stamp Duty Reserve Tax)", category: "Stockbrokers & Wealth", definition: "UK 0.5% tax typically levied on electronic share purchases." },
    { term: "ISA Allowance", category: "Stockbrokers & Wealth", definition: "Annual statutory limit for tax-free UK ISA contributions." },
    { term: "CGT (Capital Gains Tax)", category: "Stockbrokers & Wealth", definition: "UK tax charged on realised profits from asset disposals." },
    { term: "Bed and ISA", category: "Stockbrokers & Wealth", definition: "Selling holdings in a general account to rebuy inside an ISA." },
    { term: "Best Execution", category: "Stockbrokers & Wealth", definition: "Duty to obtain the best possible result for client orders." },
    { term: "DVP (Delivery Versus Payment)", category: "Stockbrokers & Wealth", definition: "Settlement mechanism exchanging stock simultaneously for cash." },
    { term: "CASS (Client Assets Sourcebook)", category: "Stockbrokers & Wealth", definition: "FCA rules protecting segregated client money and custody assets." },
    { term: "SIPP", category: "Stockbrokers & Wealth", definition: "Self-Invested Personal Pension offering broad asset choice." },
    { term: "MPS (Model Portfolio Service)", category: "Stockbrokers & Wealth", definition: "Discretionary managed baskets aligned to defined risk profiles." },
    { term: "Dividend Voucher", category: "Stockbrokers & Wealth", definition: "Certificate evidencing dividend paid for tax reconciliation." },
    { term: "Withholding Tax Reclaim", category: "Stockbrokers & Wealth", definition: "Claim recovering excess foreign tax deducted on dividends." },
    { term: "Rebalancing Drift", category: "Stockbrokers & Wealth", definition: "Variance between actual portfolio weights and target mandate." },

    // --- 7. Accountants & Tax (25) ---
    { term: "CT600", category: "Accountants & Tax", definition: "UK statutory Corporation Tax return submitted to HMRC." },
    { term: "MTD (Making Tax Digital)", category: "Accountants & Tax", definition: "HMRC digital record-keeping and electronic VAT filing regime." },
    { term: "HMRC Gateway Receipt", category: "Accountants & Tax", definition: "Correlation confirmation proving statutory filing was received." },
    { term: "SA100 (Self-Assessment)", category: "Accountants & Tax", definition: "Annual UK personal income and capital gains tax return." },
    { term: "SA302", category: "Accountants & Tax", definition: "HMRC tax calculation summary often requested by lenders." },
    { term: "iXBRL", category: "Accountants & Tax", definition: "Machine-readable tagging format for statutory accounts and returns." },
    { term: "Confirmation Statement (CS01)", category: "Accountants & Tax", definition: "Annual Companies House filing verifying corporate details." },
    { term: "Trial Balance", category: "Accountants & Tax", definition: "Listing of all nominal ledger debit and credit balances." },
    { term: "Accruals and Prepayments", category: "Accountants & Tax", definition: "Period-end adjustments matching income and costs correctly." },
    { term: "Aged Debtors Ledger", category: "Accountants & Tax", definition: "Report categorising unpaid customer invoices by overdue age." },
    { term: "Aged Creditors Ledger", category: "Accountants & Tax", definition: "Report listing unpaid supplier bills by due-date bracket." },
    { term: "CIS (Construction Industry Scheme)", category: "Accountants & Tax", definition: "HMRC tax deduction scheme for UK construction subcontractors." },
    { term: "PAYE RTI (FPS / EPS)", category: "Accountants & Tax", definition: "Real-time payroll submissions sent to HMRC each pay cycle." },
    { term: "P11D", category: "Accountants & Tax", definition: "Annual return reporting employee benefits in kind." },
    { term: "P60", category: "Accountants & Tax", definition: "Year-end summary of employee pay and tax deducted." },
    { term: "R&D Tax Relief", category: "Accountants & Tax", definition: "Corporation Tax relief for qualifying technical innovation." },
    { term: "FRS 102 / FRS 105", category: "Accountants & Tax", definition: "UK Financial Reporting Standards for SME and micro-entities." },
    { term: "Audit Trail", category: "Accountants & Tax", definition: "Sequential record linking entries back to source documents." },
    { term: "Engagement Letter", category: "Accountants & Tax", definition: "Contract defining scope, fees and duties with the client." },
    { term: "UTR (Unique Taxpayer Reference)", category: "Accountants & Tax", definition: "Ten-digit HMRC identifier assigned to each UK taxpayer." },
    { term: "VCT / EIS / SEIS", category: "Accountants & Tax", definition: "UK statutory tax-relief schemes for qualifying early ventures." },
    { term: "Capital Allowances (AIA)", category: "Accountants & Tax", definition: "Tax relief allowing write-off of qualifying equipment spend." },
    { term: "Dividend Minute", category: "Accountants & Tax", definition: "Board resolution recording formal approval of a dividend." },
    { term: "VAT Reverse Charge", category: "Accountants & Tax", definition: "Rule shifting VAT accounting responsibility to the customer." },
    { term: "Payment on Account", category: "Accountants & Tax", definition: "Advance Self-Assessment instalments due January and July." },

    // --- 8. IT & Software Support (25) ---
    { term: "SLA (Service Level Agreement)", category: "IT & Software Support", definition: "Contractual target for incident response and resolution times." },
    { term: "RMM (Remote Monitoring)", category: "IT & Software Support", definition: "Tooling tracking endpoint health, alerts and patch compliance." },
    { term: "MFA (Multi-Factor Authentication)", category: "IT & Software Support", definition: "Second verification factor protecting account sign-ins." },
    { term: "SSO (Single Sign-On)", category: "IT & Software Support", definition: "Central identity login granting access to multiple apps." },
    { term: "P1 Critical Incident", category: "IT & Software Support", definition: "Highest-severity outage halting core business operations." },
    { term: "RTO (Recovery Time Objective)", category: "IT & Software Support", definition: "Maximum acceptable downtime to restore a service after outage." },
    { term: "RPO (Recovery Point Objective)", category: "IT & Software Support", definition: "Maximum acceptable data-loss window measured in time." },
    { term: "TLS Certificate", category: "IT & Software Support", definition: "Digital certificate encrypting network traffic and verifying hosts." },
    { term: "DNS Record (A / CNAME / MX)", category: "IT & Software Support", definition: "Domain mapping controlling websites and email delivery." },
    { term: "SPF / DKIM / DMARC", category: "IT & Software Support", definition: "Email authentication records preventing domain spoofing." },
    { term: "EDR (Endpoint Detection)", category: "IT & Software Support", definition: "Security agent monitoring devices for malware and intrusion." },
    { term: "Patch Tuesday", category: "IT & Software Support", definition: "Monthly cycle releasing security updates for core systems." },
    { term: "CVE (Common Vulnerabilities)", category: "IT & Software Support", definition: "Standard identifier cataloguing known security flaws." },
    { term: "Zero-Day Vulnerability", category: "IT & Software Support", definition: "Security flaw exploited before an official vendor patch exists." },
    { term: "SMB / CIFS Share", category: "IT & Software Support", definition: "Local office network protocol serving shared folders and files." },
    { term: "VLAN (Virtual LAN)", category: "IT & Software Support", definition: "Logical network segment isolating sensitive traffic and devices." },
    { term: "VPN Concentrator", category: "IT & Software Support", definition: "Gateway terminating encrypted remote access tunnels." },
    { term: "UPS (Uninterruptible Power)", category: "IT & Software Support", definition: "Battery backup keeping servers running through power cuts." },
    { term: "Air-Gapped Host", category: "IT & Software Support", definition: "Machine physically isolated from the public internet." },
    { term: "Immutable Backup", category: "IT & Software Support", definition: "Write-once backup snapshot protected from ransomware changes." },
    { term: "MDM (Mobile Device Management)", category: "IT & Software Support", definition: "Central policy control for company laptops and phones." },
    { term: "CMDB", category: "IT & Software Support", definition: "Inventory mapping hardware assets, licences and dependencies." },
    { term: "EOL (End of Life)", category: "IT & Software Support", definition: "Date when a vendor ceases security updates for a product." },
    { term: "MTTR (Mean Time to Resolve)", category: "IT & Software Support", definition: "Average duration from incident alert to verified restoration." },
    { term: "Root Cause Analysis (RCA)", category: "IT & Software Support", definition: "Post-incident report explaining cause and preventive fixes." },

    // --- 9. Authors, Composers & Talent (25) ---
    { term: "PRS for Music", category: "Authors, Composers & Talent", definition: "UK collecting society managing public performance royalties." },
    { term: "MCPS", category: "Authors, Composers & Talent", definition: "Society licensing mechanical reproduction of musical works." },
    { term: "Cue Sheet", category: "Authors, Composers & Talent", definition: "Timed log listing music used in film, TV or broadcast." },
    { term: "Sync Licence", category: "Authors, Composers & Talent", definition: "Permission pairing a composition with visual media." },
    { term: "Master Use Licence", category: "Authors, Composers & Talent", definition: "Permission to use a specific sound recording in media." },
    { term: "Publishing Split", category: "Authors, Composers & Talent", definition: "Agreed ownership percentage between writers and publishers." },
    { term: "Neighbouring Rights (PPL)", category: "Authors, Composers & Talent", definition: "Royalties owed to performers and recording owners for airplay." },
    { term: "Broadcast Repeat Fee", category: "Authors, Composers & Talent", definition: "Residual payment triggered when a programme is re-aired." },
    { term: "Equity Residual", category: "Authors, Composers & Talent", definition: "Contractual repeat payment due to UK performing artists." },
    { term: "SAG-AFTRA Residual", category: "Authors, Composers & Talent", definition: "Ongoing reuse fee owed under US screen performer agreements." },
    { term: "Advance Recoupment", category: "Authors, Composers & Talent", definition: "Recovery of an upfront advance before new royalties pay out." },
    { term: "Sub-Publisher Statement", category: "Authors, Composers & Talent", definition: "Foreign territory royalty accounting report and remittance." },
    { term: "ISBN", category: "Authors, Composers & Talent", definition: "Unique thirteen-digit identifier assigned to a book edition." },
    { term: "ISRC", category: "Authors, Composers & Talent", definition: "Standard code identifying an individual sound recording." },
    { term: "ISWC", category: "Authors, Composers & Talent", definition: "Global code identifying the underlying musical composition." },
    { term: "Option Clause", category: "Authors, Composers & Talent", definition: "Publisher right to bid first on a creator's next work." },
    { term: "Reversion of Rights", category: "Authors, Composers & Talent", definition: "Return of copyright control once out-of-print triggers occur." },
    { term: "Subsidiary Rights", category: "Authors, Composers & Talent", definition: "Translation, audio, serial or adaptation rights in a work." },
    { term: "Net Receipts", category: "Authors, Composers & Talent", definition: "Gross income less agreed direct costs before royalty split." },
    { term: "Commission Milestone", category: "Authors, Composers & Talent", definition: "Scheduled fee tranche tied to score or draft delivery." },
    { term: "Buy-Out Fee", category: "Authors, Composers & Talent", definition: "One-off payment replacing ongoing future royalty claims." },
    { term: "Audit Clause", category: "Authors, Composers & Talent", definition: "Contractual right to inspect publisher royalty accounting." },
    { term: "Territory Exclusion", category: "Authors, Composers & Talent", definition: "Countries carved out from a licensing or distribution grant." },
    { term: "Chain of Title", category: "Authors, Composers & Talent", definition: "Unbroken sequence of contracts proving clean IP ownership." },
    { term: "PLR (Public Lending Right)", category: "Authors, Composers & Talent", definition: "UK payment to authors based on public library loans." },

    // --- 10. Art Galleries & Fine Art (25) ---
    { term: "Consignment Agreement", category: "Art Galleries & Fine Art", definition: "Contract placing an artwork with a gallery for sale on split." },
    { term: "COA (Certificate of Authenticity)", category: "Art Galleries & Fine Art", definition: "Signed document confirming a work's creator and details." },
    { term: "Provenance Chain", category: "Art Galleries & Fine Art", definition: "Documented ownership history tracing a work from its origin." },
    { term: "ARR (Artist's Resale Right)", category: "Art Galleries & Fine Art", definition: "Statutory UK royalty payable on qualifying secondary sales." },
    { term: "Condition Report", category: "Art Galleries & Fine Art", definition: "Detailed inspection noting marks, framing and conservation." },
    { term: "Catalogue Raisonné", category: "Art Galleries & Fine Art", definition: "Definitive scholarly listing of all known works by an artist." },
    { term: "Nail-to-Nail Insurance", category: "Art Galleries & Fine Art", definition: "Transit and exhibition cover from origin wall to destination." },
    { term: "Gallery Split (50/50)", category: "Art Galleries & Fine Art", definition: "Agreed revenue division between gallery and artist on sale." },
    { term: "Reserve Price", category: "Art Galleries & Fine Art", definition: "Confidential minimum price below which a lot will not sell." },
    { term: "Hammer Price", category: "Art Galleries & Fine Art", definition: "Winning auction bid excluding buyer's premium and taxes." },
    { term: "Buyer's Premium", category: "Art Galleries & Fine Art", definition: "Percentage fee charged by an auction house on top of hammer." },
    { term: "Export Licence (DCMS)", category: "Art Galleries & Fine Art", definition: "UK permission required before exporting qualifying cultural works." },
    { term: "Waverley Criteria", category: "Art Galleries & Fine Art", definition: "UK tests assessing national importance for export deferral." },
    { term: "Temporary Admission", category: "Art Galleries & Fine Art", definition: "Customs relief deferring VAT on imported works for sale/viewing." },
    { term: "Art Loss Register Check", category: "Art Galleries & Fine Art", definition: "Database screening confirming a work is not reported stolen." },
    { term: "Edition Number", category: "Art Galleries & Fine Art", definition: "Fraction marking a print or cast within a limited series." },
    { term: "Artist's Proof (AP)", category: "Art Galleries & Fine Art", definition: "Small extra impression reserved outside the numbered edition." },
    { term: "Crate & Bonded Storage", category: "Art Galleries & Fine Art", definition: "Museum-grade packing and tax-deferred secure warehouse storage." },
    { term: "Loan Agreement", category: "Art Galleries & Fine Art", definition: "Terms governing temporary display of a work by an institution." },
    { term: "Net Proceeds Settlement", category: "Art Galleries & Fine Art", definition: "Payout statement showing sale price less framing and shipping." },
    { term: "AML Art Market Participant", category: "Art Galleries & Fine Art", definition: "HMRC-supervised gallery obligation for high-value trades." },
    { term: "Framing & Conservation", category: "Art Galleries & Fine Art", definition: "Specialist treatment preserving canvas, paper or sculpture." },
    { term: "Viewing Room Dossier", category: "Art Galleries & Fine Art", definition: "Curated PDF pack presenting works, dimensions and pricing." },
    { term: "First Refusal Clause", category: "Art Galleries & Fine Art", definition: "Option giving a gallery or museum priority on future resale." },
    { term: "Estate Authentication", category: "Art Galleries & Fine Art", definition: "Formal verification issued by a late artist's estate committee." },
  ];

  // 10 synthetic .example scenarios — one per tile on the main page.
  const SCENARIOS = {
    legal: {
      category: "Barristers & KCs",
      label: "1. Barristers & KCs — Late Disclosure Bundle & Skeleton Argument",
      short: "Barristers & KCs",
      sender: "claire.ashford@ashford-solicitors.example",
      recipient: "clerks@temple-chambers-demo.example",
      subject:
        "URGENT: Late Disclosure Bundle & Skeleton Argument — Ref TC-2026-418",
      body:
        "Dear Clerks,\n\n" +
        "We act for the Claimant in Meridian Fabrication Ltd v Northbridge " +
        "Holdings (Claim Ref TC-2026-418). Opposing solicitors served a " +
        "420-page supplemental Disclosure Bundle at 16:40 today, two working " +
        "days before the PTR.\n\n" +
        "Could Counsel review the correspondence for LPP risks and update " +
        "the Skeleton Argument before 10:00 on Thursday 24 December? We " +
        "confirm the revised Brief Fee of GBP 6,500 plus agreed Refresher " +
        "terms of GBP 2,250 per day, subject to BSB confidentiality rules.\n\n" +
        "Please confirm receipt today.\n\n" +
        "Kind regards,\nClaire Ashford\nPartner, Ashford Solicitors (Demo)",
    },
    "family-office": {
      category: "Family Offices",
      label: "2. Family Offices — Capital Call Notice & Custodian Check",
      short: "Family Offices",
      sender: "ops@alderney-capital-demo.example",
      recipient: "office@hampstead-trustees.example",
      subject:
        "Capital Call Notice No. 7 — Aldersgate Fund IV (GBP 450,000)",
      body:
        "Dear Trustee Team,\n\n" +
        "Please accept this formal Capital Call notice under Aldersgate " +
        "Infrastructure Fund IV (Ref AF4-CC-007). As LP, your commitment " +
        "tranche due is GBP 450,000, payable by 16:00 on 8 January 2027 " +
        "per the Drawdown Schedule.\n\n" +
        "Our Q4 Custodian Statement and updated NAV report follow next week " +
        "alongside a GBP 112,000 Distribution Notice from Fund II for " +
        "reconciliation. Please also verify UBO details before settlement.\n\n" +
        "Regards,\nFund Operations\nAlderney Capital Partners (Demo)",
    },
    medical: {
      category: "Surgeons & Consultants",
      label: "3. Surgeons & Consultants — Medico-Legal Chronology & Part 35",
      short: "Medical",
      sender: "david.turner@oakbridge-legal.example",
      recipient: "secretary@harley-demo-clinic.example",
      subject:
        "Medico-Legal Chronology & Part 35 Report Request — File ML-8842",
      body:
        "Dear Practice Manager,\n\n" +
        "Regarding file ML-8842 (fictional orthopaedic review), we require " +
        "a Medico-Legal Chronology from a 1,450-page scanned bundle ahead " +
        "of the Part 35 Report deadline on 15 January 2027.\n\n" +
        "Please confirm Pre-Authorisation Code PA-77402 covers GBP 3,400, " +
        "flag any potential Shortfall Invoice, and advise how to transfer " +
        "records under Caldicott Principles and your DSPT controls.\n\n" +
        "Many thanks,\nDavid Turner\nOakbridge Litigation (Demo)",
    },
    estate: {
      category: "Estate Agents",
      label: "4. Estate Agents — AML Source of Funds & Exchange Deadline",
      short: "Estate Agents",
      sender: "helen.brooks@camden-conveyancing.example",
      recipient: "sales@heath-estates-demo.example",
      subject:
        "AML Source of Funds & Compliance Pack — 14 Willow Mews (NW3)",
      body:
        "Dear Sales Progression Team,\n\n" +
        "Following the Memorandum of Sale for 14 Willow Mews, Hampstead " +
        "(agreed STC price GBP 1,850,000, Ref WM-14), we still require the " +
        "buyer's AML / Source of Funds pack before approving Exchange of " +
        "Contracts.\n\n" +
        "Please also request current CP12, EICR, and EPC certificates plus " +
        "the completed TA6 Property Information Form so enquiries close by " +
        "12 January 2027.\n\n" +
        "Kind regards,\nHelen Brooks\nCamden Conveyancing LLP (Demo)",
    },
    insurance: {
      category: "Insurance Brokers",
      label: "5. Insurance Brokers — Renewal Warranty & Subjectivity Alert",
      short: "Insurance",
      sender: "owen.griffiths@lime-underwriting-demo.example",
      recipient: "renewals@city-broker-demo.example",
      subject:
        "Renewal Terms & Subjectivity Alert — Fine Art Policy FA-2026-90",
      body:
        "Dear Broker,\n\n" +
        "Attached are renewal terms for Belsize Gallery (Demo) under " +
        "policy FA-2026-90 (MRC slip attached). Annual premium is GBP 24,800 " +
        "plus IPT, with a strict 30-day PPW.\n\n" +
        "Note one new Subjectivity: an updated alarm certificate and signed " +
        "Statement of Fact are required before 15 January 2027. Kindly " +
        "confirm whether the recent MTA transit extension remains active " +
        "and verify LMA3100 sanctions compliance.\n\n" +
        "Regards,\nOwen Griffiths\nLime Underwriting (Demo)",
    },
    stockbrokers: {
      category: "Stockbrokers & Wealth",
      label: "6. Stockbrokers & Wealth — Corporate Action & CREST Check",
      short: "Stockbrokers",
      sender: "actions@albion-custody-demo.example",
      recipient: "desk@city-wealth-demo.example",
      subject:
        "MANDATORY RESPONSE: Voluntary Tender Offer — ISIN GB000TEST1234",
      body:
        "Dear Advisory Desk,\n\n" +
        "Please note a Voluntary Tender Offer Corporate Action on Northsea " +
        "Energy PLC (ISIN GB000TEST1234, SEDOL B9TEST1). Election deadline " +
        "for CREST Settlement is 13:00 on 6 January 2027.\n\n" +
        "We also flagged one unmatched Contract Note for GBP 128,500 on " +
        "T+1 Settlement (including SDRT). Please check your Suitability " +
        "Report and CASS segregation record before submitting client " +
        "instructions.\n\n" +
        "Regards,\nCorporate Actions Team\nAlbion Custody (Demo)",
    },
    accountants: {
      category: "Accountants & Tax",
      label: "7. Accountants & Tax — CT600 Approval & MTD Receipt Check",
      short: "Accountants",
      sender: "maya.patel@kestrel-design-demo.example",
      recipient: "tax@northlondon-ca.example",
      subject: "CT600 Approval & MTD VAT Receipt Check — Ref KD-309",
      body:
        "Hi Team,\n\n" +
        "Thank you for the draft CT600 for Kestrel Design Ltd (Ref KD-309). " +
        "Before I sign, please confirm the R&D Tax Relief adjustment of " +
        "GBP 18,400, verify the Aged Debtors Ledger matches the Trial " +
        "Balance, and confirm last quarter's MTD filing produced an HMRC " +
        "Gateway Receipt.\n\n" +
        "Our board meets next Tuesday at 11:00 and the statutory filing " +
        "deadline is 31 December 2026.\n\n" +
        "Best,\nMaya Patel\nFinance Director, Kestrel Design (Demo)",
    },
    "it-support": {
      category: "IT & Software Support",
      label: "8. IT & Software Support — P1 VPN Outage & TLS Expiry",
      short: "IT Support",
      sender: "alerts@highgate-ops-demo.example",
      recipient: "servicedesk@nw-msp-demo.example",
      subject:
        "P1 CRITICAL: VPN Concentrator Outage & SLA Breach Risk — TK-4491",
      body:
        "Hi Service Desk,\n\n" +
        "Our primary VPN Concentrator failed over at 08:12 today (Ticket " +
        "TK-4491), blocking 38 remote staff from accessing the SMB / CIFS " +
        "Share. Our SLA response window expires in 45 minutes and RTO is " +
        "2 hours.\n\n" +
        "Separately, RMM reports the external TLS Certificate expires in " +
        "6 days and two laptops lack MFA enforcement. Please confirm RCA " +
        "timeline and whether the Immutable Backup job ran overnight.\n\n" +
        "Thanks,\nSamir Rao\nOperations Lead, Highgate Chambers IT (Demo)",
    },
    talent: {
      category: "Authors, Composers & Talent",
      label: "9. Authors, Composers & Talent — Cue Sheet & Royalty Audit",
      short: "Talent & Music",
      sender: "royalties@solstice-pub-demo.example",
      recipient: "studio@hampstead-composer.example",
      subject:
        "Q4 Cue Sheet Discrepancy & Sync Licence Statement — Ref CS-712",
      body:
        "Dear Studio Manager,\n\n" +
        "During our quarterly audit of series 'Northern Harbour' (Ref " +
        "CS-712), we spotted a missing Cue Sheet entry across three " +
        "international broadcasts affecting PRS for Music and MCPS income " +
        "(estimated shortfall GBP 9,200).\n\n" +
        "Please supply the ISWC codes, signed Sync Licence, and confirmed " +
        "Publishing Split by 14 January 2027 so we can submit a claim for " +
        "the Broadcast Repeat Fee before Advance Recoupment closes.\n\n" +
        "Kind regards,\nHannah Cole\nSolstice Publishing (Demo)",
    },
    galleries: {
      category: "Art Galleries & Fine Art",
      label: "10. Art Galleries & Fine Art — Consignment, COA & ARR Check",
      short: "Art Galleries",
      sender: "registrar@mayfair-collector-demo.example",
      recipient: "director@belsize-gallery-demo.example",
      subject:
        "Consignment Agreement, Provenance Chain & Export Check — Lot BG-19",
      body:
        "Dear Gallery Director,\n\n" +
        "Ahead of the GBP 185,000 sale of Lot BG-19 ('Winter Heath II', " +
        "demo work), please send the signed Consignment Agreement, COA, " +
        "full Provenance Chain, and latest Condition Report.\n\n" +
        "Because the buyer resides abroad, confirm whether a DCMS Export " +
        "Licence applies, verify the Art Loss Register Check, calculate " +
        "any ARR royalty payable, and confirm Nail-to-Nail Insurance before " +
        "dispatch on 20 January 2027.\n\n" +
        "With best regards,\nArthur Penn\nPenn Fine Art Advisory (Demo)",
    },
  };

  // Helper to resolve matching dictionary definitions cleanly by term name.
  const GLOSSARY_MAP = Object.create(null);
  GLOSSARY.forEach((g) => {
    GLOSSARY_MAP[g.term] = g;
  });

  function pickTerms(names) {
    return names.map((n) => GLOSSARY_MAP[n]).filter(Boolean);
  }

  function makePreloaded(triage, matchedCount) {
    return {
      ok: true,
      engine: "Heath & City",
      latency_ms: 0,
      glossary_total: GLOSSARY.length,
      glossary_matched: matchedCount,
      triage,
    };
  }

  // Tailored pre-classified briefings for all 10 synthetic office scenarios.
  const PRELOADED_RESULTS = {
    legal: makePreloaded({
      recommended_bucket: "urgent_action",
      recommended_bucket_name: "Urgent Action / Deadline",
      priority: "P0",
      priority_label: "Urgent — Immediate",
      confidence: 0.96,
      rationale:
        "A 420-page late Disclosure Bundle arrived two working days before " +
        "the PTR with a hard Skeleton Argument deadline on Thursday at " +
        "10:00 and LPP screening requested.",
      category_scores: [
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.96 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.89 },
        { bucket: "document_prep", name: "Document Review & Drafting", confidence: 0.81 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.68 },
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.46 },
      ],
      executive_summary:
        "Ashford Solicitors served a 420-page supplemental Disclosure Bundle " +
        "in Meridian Fabrication Ltd v Northbridge Holdings ahead of the " +
        "PTR. Counsel is asked to check LPP risks and update the Skeleton " +
        "Argument by 10:00 on Thursday 24 December, with revised Brief Fee " +
        "and Refresher terms confirmed.",
      extracted_details: {
        practice_area: "Barristers & KCs",
        client_or_party: "Meridian Fabrication Ltd (Claimant)",
        reference: "TC-2026-418",
        monetary_value: "GBP 6,500 Brief Fee + GBP 2,250/day Refresher",
        key_deadline: "10:00, Thursday 24 December",
      },
      risk_and_compliance_flags: [
        "Late supplemental bundle requires urgent LPP privilege screening.",
        "Tight 48-hour turnaround before the Pre-Trial Review (PTR).",
        "Handle strictly within BSB confidentiality obligations.",
      ],
      recognised_terms: pickTerms([
        "Disclosure Bundle",
        "PTR (Pre-Trial Review)",
        "LPP (Legal Professional Privilege)",
        "Skeleton Argument",
        "Brief Fee",
        "Refresher",
        "BSB (Bar Standards Board)",
      ]),
      recommended_actions: [
        "Confirm receipt with Claire Ashford immediately.",
        "Log revised Brief Fee (GBP 6,500) and Refresher in chambers diary.",
        "Ring-fence counsel time for LPP review and skeleton update.",
        "Flag the 10:00 Thursday deadline on the morning briefing screen.",
      ],
      suggested_reply:
        "Dear Claire,\n\nThank you for your email regarding Claim Ref " +
        "TC-2026-418. We confirm receipt of the supplemental Disclosure " +
        "Bundle and note the 10:00 Thursday deadline for the updated " +
        "Skeleton Argument, together with the agreed Brief Fee and " +
        "Refresher terms. Counsel will review promptly and we will confirm " +
        "timetable availability shortly.\n\nKind regards,\nClerks Room",
    }, 7),

    "family-office": makePreloaded({
      recommended_bucket: "billing_accounts",
      recommended_bucket_name: "Billing, Fees & Accounts",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.94,
      rationale:
        "Formal Capital Call for GBP 450,000 requires treasury scheduling " +
        "and UBO verification before 8 January, alongside a GBP 112,000 " +
        "Distribution Notice reconciliation.",
      category_scores: [
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.94 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.72 },
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.61 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.44 },
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.31 },
      ],
      executive_summary:
        "Alderney Capital Partners has issued Capital Call Notice No. 7 for " +
        "GBP 450,000 under Aldersgate Infrastructure Fund IV, payable by " +
        "16:00 on 8 January 2027. The Q4 Custodian Statement and NAV report " +
        "follow next week with a GBP 112,000 Fund II Distribution Notice.",
      extracted_details: {
        practice_area: "Family Offices",
        client_or_party: "Alderney Capital Partners (Demo)",
        reference: "AF4-CC-007",
        monetary_value: "GBP 450,000 call / GBP 112,000 distribution",
        key_deadline: "16:00, 8 January 2027",
      },
      risk_and_compliance_flags: [
        "Verify wire instructions independently against prior fund notices.",
        "Confirm UBO documentation is current prior to cash settlement.",
      ],
      recognised_terms: pickTerms([
        "Capital Call",
        "LP (Limited Partner)",
        "Drawdown Schedule",
        "Custodian Statement",
        "NAV (Net Asset Value)",
        "Distribution Notice",
        "UBO (Ultimate Beneficial Owner)",
      ]),
      recommended_actions: [
        "Check GBP 450,000 liquidity against the trust cash ledger.",
        "Schedule trustee sign-off ahead of 8 January 2027.",
        "Match GBP 112,000 Fund II distribution upon custodian receipt.",
      ],
      suggested_reply:
        "Dear Fund Operations,\n\nThank you for Capital Call Notice " +
        "AF4-CC-007 for GBP 450,000. We have logged the 8 January 2027 " +
        "deadline for trustee review and await the Q4 Custodian Statement, " +
        "NAV report, and Fund II Distribution Notice for reconciliation.\n\n" +
        "Kind regards,\nTrustee Office",
    }, 7),

    medical: makePreloaded({
      recommended_bucket: "document_prep",
      recommended_bucket_name: "Document Review & Drafting",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.93,
      rationale:
        "Instructing solicitors request a Medico-Legal Chronology from a " +
        "1,450-page bundle ahead of a Part 35 Report, plus pre-authorisation " +
        "and Caldicott/DSPT transfer checks.",
      category_scores: [
        { bucket: "document_prep", name: "Document Review & Drafting", confidence: 0.93 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.84 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.77 },
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.52 },
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.39 },
      ],
      executive_summary:
        "Oakbridge Litigation seeks a Medico-Legal Chronology covering " +
        "1,450 scanned pages for file ML-8842 ahead of a 15 January 2027 " +
        "Part 35 Report deadline. The clinic must confirm insurer " +
        "Pre-Authorisation Code PA-77402 covers GBP 3,400 and agree a " +
        "secure transfer pathway meeting Caldicott Principles and DSPT.",
      extracted_details: {
        practice_area: "Surgeons & Consultants",
        client_or_party: "Oakbridge Litigation (Demo)",
        reference: "ML-8842 / PA-77402",
        monetary_value: "GBP 3,400 fee quote",
        key_deadline: "15 January 2027",
      },
      risk_and_compliance_flags: [
        "Patient records must be transferred strictly via DSPT-compliant route.",
        "Confirm no shortfall gap between insurer allowance and GBP 3,400 quote.",
      ],
      recognised_terms: pickTerms([
        "Medico-Legal Chronology",
        "Part 35 Report",
        "Pre-Authorisation Code",
        "Shortfall Invoice",
        "Caldicott Principles",
        "DSPT",
      ]),
      recommended_actions: [
        "Verify Pre-Authorisation Code PA-77402 against insurer fee schedule.",
        "Send approved secure upload link complying with Caldicott/DSPT.",
        "Reserve local bundle processing window for the 1,450-page scan.",
      ],
      suggested_reply:
        "Dear David,\n\nThank you for your instruction on file ML-8842. We " +
        "note the 15 January 2027 Part 35 Report deadline and are checking " +
        "Pre-Authorisation Code PA-77402 against our fee quote. We will " +
        "follow up shortly with our approved secure transfer method.\n\n" +
        "Kind regards,\nPractice Secretary",
    }, 6),

    estate: makePreloaded({
      recommended_bucket: "compliance_risk",
      recommended_bucket_name: "Compliance, Privacy & Risk",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.92,
      rationale:
        "Conveyancers cannot approve Exchange of Contracts on a GBP 1.85m " +
        "sale until AML / Source of Funds verification and statutory safety " +
        "certificates are supplied.",
      category_scores: [
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.92 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.80 },
        { bucket: "document_prep", name: "Document Review & Drafting", confidence: 0.68 },
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.55 },
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.34 },
      ],
      executive_summary:
        "Camden Conveyancing LLP requires the buyer's AML / Source of Funds " +
        "pack before approving Exchange of Contracts for 14 Willow Mews " +
        "(GBP 1,850,000 STC). They also request CP12, EICR, EPC, and the " +
        "completed TA6 Property Information Form to close enquiries by " +
        "12 January 2027.",
      extracted_details: {
        practice_area: "Estate Agents",
        client_or_party: "Camden Conveyancing LLP (Demo)",
        reference: "WM-14 (14 Willow Mews, NW3)",
        monetary_value: "GBP 1,850,000 (agreed STC)",
        key_deadline: "12 January 2027",
      },
      risk_and_compliance_flags: [
        "Exchange blocked until statutory AML / Source of Funds clears.",
        "Confirm valid CP12 and EICR certificates are on file.",
      ],
      recognised_terms: pickTerms([
        "Memorandum of Sale",
        "STC (Subject to Contract)",
        "AML / Source of Funds",
        "Exchange of Contracts",
        "CP12",
        "EICR",
        "EPC (Energy Performance Certificate)",
        "TA6 Property Information Form",
      ]),
      recommended_actions: [
        "Chase buyer for outstanding AML / Source of Funds bank evidence.",
        "Request vendor's current CP12, EICR, EPC, and signed TA6 form.",
        "Update chain progression tracker against the 12 January deadline.",
      ],
      suggested_reply:
        "Dear Helen,\n\nThank you for the update on 14 Willow Mews " +
        "(Ref WM-14). We are requesting the outstanding AML / Source of " +
        "Funds documents from the buyer and confirming the CP12, EICR, EPC " +
        "and TA6 form with the vendor ahead of 12 January 2027.\n\n" +
        "Kind regards,\nSales Progression Team",
    }, 8),

    insurance: makePreloaded({
      recommended_bucket: "third_party",
      recommended_bucket_name: "Insurers, Suppliers & Third Parties",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.91,
      rationale:
        "Underwriter issued fine art renewal terms carrying a 30-day PPW, " +
        "alarm subjectivity, signed Statement of Fact requirement, and " +
        "LMA3100 sanctions check ahead of 15 January inception.",
      category_scores: [
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.91 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.85 },
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.54 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.49 },
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.41 },
      ],
      executive_summary:
        "Lime Underwriting returned renewal terms for Belsize Gallery " +
        "(FA-2026-90) at GBP 24,800 plus IPT with a 30-day PPW. Cover " +
        "requires an updated alarm certificate, signed Statement of Fact, " +
        "confirmation of the MTA transit extension, and LMA3100 sanctions " +
        "clearance before 15 January 2027.",
      extracted_details: {
        practice_area: "Insurance Brokers",
        client_or_party: "Belsize Gallery (Demo)",
        reference: "FA-2026-90",
        monetary_value: "GBP 24,800 + IPT annual premium",
        key_deadline: "15 January 2027",
      },
      risk_and_compliance_flags: [
        "New alarm subjectivity must be cleared before cover binds in full.",
        "Strict 30-day PPW creates automatic cancellation risk if missed.",
        "Confirm LMA3100 sanctions compliance prior to renewal.",
      ],
      recognised_terms: pickTerms([
        "MRC (Market Reform Contract)",
        "IPT (Insurance Premium Tax)",
        "PPW (Premium Payment Warranty)",
        "Subjectivity",
        "Statement of Fact",
        "MTA (Mid-Term Adjustment)",
        "LMA3100",
      ]),
      recommended_actions: [
        "Send renewal terms and Statement of Fact to Belsize Gallery today.",
        "Request updated alarm maintenance certificate before 10 January.",
        "Verify whether the MTA transit extension carries into the new year.",
      ],
      suggested_reply:
        "Dear Owen,\n\nThank you for the renewal terms on policy FA-2026-90. " +
        "We are reviewing the MRC slip, Statement of Fact and alarm " +
        "subjectivity with the client ahead of 15 January 2027, and will " +
        "confirm the MTA transit status and LMA3100 checks shortly.\n\n" +
        "Kind regards,\nRenewals Desk",
    }, 7),

    stockbrokers: makePreloaded({
      recommended_bucket: "urgent_action",
      recommended_bucket_name: "Urgent Action / Deadline",
      priority: "P0",
      priority_label: "Urgent — Immediate",
      confidence: 0.95,
      rationale:
        "Mandatory-response Corporate Action tender offer carries a firm " +
        "CREST deadline alongside an unmatched GBP 128,500 T+1 Contract " +
        "Note requiring CASS reconciliation.",
      category_scores: [
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.95 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.79 },
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.74 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.52 },
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.36 },
      ],
      executive_summary:
        "Albion Custody flagged a Voluntary Tender Offer on Northsea Energy " +
        "PLC (ISIN GB000TEST1234) requiring client election instructions " +
        "for CREST Settlement by 13:00 on 6 January 2027. Separately, a " +
        "GBP 128,500 T+1 Contract Note including SDRT remains unmatched " +
        "and requires Suitability Report and CASS checks.",
      extracted_details: {
        practice_area: "Stockbrokers & Wealth",
        client_or_party: "Northsea Energy PLC / Albion Custody (Demo)",
        reference: "ISIN GB000TEST1234 / SEDOL B9TEST1",
        monetary_value: "GBP 128,500 unmatched trade",
        key_deadline: "13:00, 6 January 2027",
      },
      risk_and_compliance_flags: [
        "Unmatched T+1 Contract Note poses immediate settlement-fail risk.",
        "CASS client-asset segregation record must be verified today.",
      ],
      recognised_terms: pickTerms([
        "Voluntary Tender Offer",
        "Corporate Action",
        "ISIN",
        "SEDOL",
        "CREST Settlement",
        "Contract Note",
        "T+1 Settlement",
        "SDRT (Stamp Duty Reserve Tax)",
        "Suitability Report",
        "CASS (Client Assets Sourcebook)",
      ]),
      recommended_actions: [
        "Resolve the unmatched GBP 128,500 Contract Note with settlements.",
        "Issue client election alert ahead of the 6 January 13:00 cut-off.",
        "Cross-check Suitability Report and CASS segregation records.",
      ],
      suggested_reply:
        "Dear Corporate Actions Team,\n\nThank you for highlighting the " +
        "Voluntary Tender Offer on GB000TEST1234 and the unmatched " +
        "GBP 128,500 Contract Note. Our settlements desk is reconciling the " +
        "T+1 trade today and we will confirm client election instructions " +
        "well ahead of 13:00 on 6 January 2027.\n\nKind regards,\n" +
        "Advisory Desk",
    }, 10),

    accountants: makePreloaded({
      recommended_bucket: "document_prep",
      recommended_bucket_name: "Document Review & Drafting",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.91,
      rationale:
        "Director requests pre-signature verification of a draft CT600, " +
        "GBP 18,400 R&D adjustment, Aged Debtors tie-out, and MTD Gateway " +
        "Receipt before the 31 December statutory filing deadline.",
      category_scores: [
        { bucket: "document_prep", name: "Document Review & Drafting", confidence: 0.91 },
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.83 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.67 },
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.58 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.42 },
      ],
      executive_summary:
        "Kestrel Design Ltd's Finance Director asked for three checks on " +
        "the draft CT600 (Ref KD-309) before signing: the GBP 18,400 R&D " +
        "Tax Relief adjustment, agreement between Aged Debtors Ledger and " +
        "Trial Balance, and confirmation of last quarter's MTD HMRC Gateway " +
        "Receipt. Board meets Tuesday; statutory deadline is 31 December.",
      extracted_details: {
        practice_area: "Accountants & Tax",
        client_or_party: "Kestrel Design Ltd (Demo)",
        reference: "KD-309",
        monetary_value: "GBP 18,400 R&D adjustment",
        key_deadline: "Board Tuesday 11:00; statutory 31 December 2026",
      },
      risk_and_compliance_flags: [
        "Missing HMRC Gateway Receipt would expose client to late penalties.",
        "Statutory Corporation Tax deadline falls on 31 December 2026.",
      ],
      recognised_terms: pickTerms([
        "CT600",
        "R&D Tax Relief",
        "Aged Debtors Ledger",
        "Trial Balance",
        "MTD (Making Tax Digital)",
        "HMRC Gateway Receipt",
      ]),
      recommended_actions: [
        "Reconcile the GBP 18,400 R&D Tax Relief schedule to working papers.",
        "Confirm Aged Debtors Ledger ties to the Trial Balance.",
        "Attach last quarter's MTD HMRC Gateway Receipt for Maya Patel.",
      ],
      suggested_reply:
        "Hi Maya,\n\nThank you for your note on Ref KD-309. We are checking " +
        "the GBP 18,400 R&D Tax Relief computation, the Aged Debtors tie-out " +
        "to Trial Balance, and your latest MTD HMRC Gateway Receipt, and " +
        "will reply ahead of Tuesday's board meeting.\n\nBest regards,\n" +
        "Tax Team",
    }, 6),

    "it-support": makePreloaded({
      recommended_bucket: "urgent_action",
      recommended_bucket_name: "Urgent Action / Deadline",
      priority: "P0",
      priority_label: "Urgent — Immediate",
      confidence: 0.98,
      rationale:
        "P1 outage blocking 38 staff from SMB shares with a 45-minute SLA " +
        "window, 2-hour RTO, expiring TLS certificate, and missing MFA " +
        "enforcement on two endpoints.",
      category_scores: [
        { bucket: "urgent_action", name: "Urgent Action / Deadline", confidence: 0.98 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.78 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.62 },
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.35 },
        { bucket: "routine_fyi", name: "Routine / For Information", confidence: 0.08 },
      ],
      executive_summary:
        "Highgate Chambers IT reported a P1 VPN Concentrator failover " +
        "(Ticket TK-4491) blocking 38 remote staff from the SMB / CIFS " +
        "Share, with 45 minutes left on SLA response and a 2-hour RTO. " +
        "They also flagged an external TLS Certificate expiring in 6 days, " +
        "two laptops missing MFA, and requested backup/RCA confirmation.",
      extracted_details: {
        practice_area: "IT & Software Support",
        client_or_party: "Highgate Chambers IT (Demo)",
        reference: "TK-4491",
        monetary_value: "Not stated (SLA breach exposure)",
        key_deadline: "SLA response 45 mins; RTO 2 hours",
      },
      risk_and_compliance_flags: [
        "Active P1 outage risks contractual SLA breach within 45 minutes.",
        "Two endpoints lack MFA enforcement (credential compromise risk).",
        "External TLS Certificate expires in 6 days.",
      ],
      recognised_terms: pickTerms([
        "P1 Critical Incident",
        "VPN Concentrator",
        "SMB / CIFS Share",
        "SLA (Service Level Agreement)",
        "RTO (Recovery Time Objective)",
        "RMM (Remote Monitoring)",
        "TLS Certificate",
        "MFA (Multi-Factor Authentication)",
        "Root Cause Analysis (RCA)",
        "Immutable Backup",
      ]),
      recommended_actions: [
        "Page on-call network engineer immediately for VPN failover triage.",
        "Verify overnight Immutable Backup completion in RMM dashboard.",
        "Schedule TLS Certificate renewal and enforce MFA on both laptops.",
        "Deliver written RCA summary once SMB share access is restored.",
      ],
      suggested_reply:
        "Hi Samir,\n\nTicket TK-4491 has been escalated as a P1 Critical " +
        "Incident and our network engineer is actively investigating the " +
        "VPN Concentrator failover against your 2-hour RTO. We are also " +
        "verifying last night's Immutable Backup, scheduling the TLS " +
        "renewal, and flagging the two MFA gaps.\n\nRegards,\nService Desk",
    }, 10),

    talent: makePreloaded({
      recommended_bucket: "billing_accounts",
      recommended_bucket_name: "Billing, Fees & Accounts",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.90,
      rationale:
        "Publisher flagged a GBP 9,200 PRS/MCPS Cue Sheet royalty shortfall " +
        "requiring ISWC codes, Sync Licence, and Publishing Split before " +
        "14 January 2027.",
      category_scores: [
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.90 },
        { bucket: "document_prep", name: "Document Review & Drafting", confidence: 0.74 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.61 },
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.45 },
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.28 },
      ],
      executive_summary:
        "Solstice Publishing's quarterly audit of 'Northern Harbour' " +
        "(Ref CS-712) identified a missing Cue Sheet entry across three " +
        "international broadcasts affecting PRS for Music and MCPS income " +
        "(estimated shortfall GBP 9,200). ISWC codes, Sync Licence, and " +
        "Publishing Split are needed by 14 January 2027.",
      extracted_details: {
        practice_area: "Authors, Composers & Talent",
        client_or_party: "Solstice Publishing (Demo)",
        reference: "CS-712 ('Northern Harbour')",
        monetary_value: "GBP 9,200 estimated shortfall",
        key_deadline: "14 January 2027",
      },
      risk_and_compliance_flags: [
        "Missing Cue Sheet claim deadline could delay Advance Recoupment.",
      ],
      recognised_terms: pickTerms([
        "Cue Sheet",
        "PRS for Music",
        "MCPS",
        "ISWC",
        "Sync Licence",
        "Publishing Split",
        "Broadcast Repeat Fee",
        "Advance Recoupment",
      ]),
      recommended_actions: [
        "Pull ISWC codes and signed Sync Licence for 'Northern Harbour'.",
        "Confirm agreed Publishing Split percentages against contract file.",
        "Return pack to Hannah Cole ahead of 14 January 2027.",
      ],
      suggested_reply:
        "Dear Hannah,\n\nThank you for flagging the missing Cue Sheet entry " +
        "under Ref CS-712. We are retrieving the ISWC codes, executed Sync " +
        "Licence, and confirmed Publishing Split so you can lodge the " +
        "GBP 9,200 Broadcast Repeat Fee claim ahead of 14 January 2027.\n\n" +
        "Kind regards,\nStudio Management",
    }, 8),

    galleries: makePreloaded({
      recommended_bucket: "compliance_risk",
      recommended_bucket_name: "Compliance, Privacy & Risk",
      priority: "P1",
      priority_label: "Today",
      confidence: 0.92,
      rationale:
        "Overseas sale of GBP 185,000 work requires provenance/authenticity " +
        "dossier, DCMS Export Licence assessment, Art Loss Register Check, " +
        "ARR royalty calculation, and Nail-to-Nail Insurance before dispatch.",
      category_scores: [
        { bucket: "compliance_risk", name: "Compliance, Privacy & Risk", confidence: 0.92 },
        { bucket: "document_prep", name: "Document Review & Drafting", confidence: 0.81 },
        { bucket: "billing_accounts", name: "Billing, Fees & Accounts", confidence: 0.56 },
        { bucket: "third_party", name: "Insurers, Suppliers & Third Parties", confidence: 0.49 },
        { bucket: "client_matter", name: "Client Matter / Casework", confidence: 0.37 },
      ],
      executive_summary:
        "Penn Fine Art Advisory requested the Consignment Agreement, COA, " +
        "Provenance Chain, and Condition Report for Lot BG-19 ('Winter " +
        "Heath II', GBP 185,000). Because the buyer is overseas, DCMS " +
        "Export Licence rules, Art Loss Register Check, ARR royalty, and " +
        "Nail-to-Nail Insurance must be confirmed prior to 20 January 2027.",
      extracted_details: {
        practice_area: "Art Galleries & Fine Art",
        client_or_party: "Penn Fine Art Advisory (Demo)",
        reference: "Lot BG-19",
        monetary_value: "GBP 185,000 sale value",
        key_deadline: "20 January 2027 (dispatch)",
      },
      risk_and_compliance_flags: [
        "Confirm DCMS Export Licence applicability before international shipping.",
        "Complete Art Loss Register Check and ARR royalty calculation.",
      ],
      recognised_terms: pickTerms([
        "Consignment Agreement",
        "COA (Certificate of Authenticity)",
        "Provenance Chain",
        "Condition Report",
        "Export Licence (DCMS)",
        "Art Loss Register Check",
        "ARR (Artist's Resale Right)",
        "Nail-to-Nail Insurance",
      ]),
      recommended_actions: [
        "Assemble signed Consignment Agreement, COA, Provenance and Condition Report.",
        "Check DCMS Export Licence threshold and Art Loss Register clearance.",
        "Calculate ARR royalty and bind Nail-to-Nail Insurance for 20 January.",
      ],
      suggested_reply:
        "Dear Arthur,\n\nThank you for your email regarding Lot BG-19 " +
        "('Winter Heath II'). We are compiling the Consignment Agreement, " +
        "COA, Provenance Chain and Condition Report, and confirming DCMS " +
        "Export Licence, Art Loss Register, ARR and Nail-to-Nail Insurance " +
        "requirements ahead of the 20 January 2027 dispatch.\n\n" +
        "With best regards,\nGallery Director",
    }, 8),
  };

  window.DEMO_DATA = Object.freeze({
    categories: CATEGORIES,
    glossary: GLOSSARY,
    scenarios: SCENARIOS,
    preloadedResults: PRELOADED_RESULTS,
  });
})();
