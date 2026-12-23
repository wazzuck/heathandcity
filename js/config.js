/**
 * ============================================================================
 * FILE: js/config.js
 * ============================================================================
 *
 * PURPOSE:
 * Centralised configuration, brand identity tokens, interactive simulation
 * presets, and plain-English domain data for the Hampstead and North West (NW)
 * London private technology showcase website. The audience is time-poor
 * professional principals: barristers and King's Counsel (KC), insurance and
 * stock brokers, composers and music publishers, and surgeons and senior
 * consultants.
 *
 * WHAT THIS FILE IS NOT FOR:
 * - This file does not perform Document Object Model (DOM) manipulation.
 * - This file does not store any confidential client, patient or personal
 *   data. Every client name, figure and reference below is invented for
 *   illustration.
 *
 * INVARIANTS:
 * 1. Every exported constant is immutable and serialisable.
 * 2. Brand identity strings live exclusively in SITE_CONFIG so that changing
 *    the provisional To Be Confirmed (TBC) practice name updates the entire
 *    User Interface (UI) from a single location.
 * 3. Copy is written in plain British English. Sentences are short, and each
 *    acronym is expanded at its first use on the page.
 * ============================================================================
 */

/**
 * Step 1: Define SITE_CONFIG.
 * Holds the provisional brand identity, geographic coverage across North West
 * London postcodes, founder credentials, and contact endpoints.
 * Consumers: js/app.js (populates [data-brand-*] nodes in index.html).
 */
export const SITE_CONFIG = Object.freeze({
  // Provisional brand name (marked TBC for effortless future replacement).
  brandName: "Heath & City Technology Hampstead",
  brandMonogram: "H·C",
  brandStatusBadge: "STATE-OF-THE-ART TECHNOLOGY FOR SMALL PRIVATE PRACTICES",
  brandTagline:
    "Quiet, private systems for small London practices",
  principalRole: "Principal Systems & Sovereign Data Architect",
  experienceYears: 17,
  primaryPostcodes: "NW3 · NW6 · NW8 · NW11 · N6 · The City",
  neighbourhoods: [
    "Hampstead (NW3)",
    "Belsize Park (NW3)",
    "St John's Wood (NW8)",
    "West Hampstead (NW6)",
    "Swiss Cottage (NW3)",
    "Highgate (N6)",
    "Hampstead Garden Suburb (NW11)",
    "Golders Green (NW11)",
    "The City of London"
  ],
  contactEmail: "contactus@heathandcity.com",
  contactPhoneDisplay: "020 4520 9114",
  contactPhoneHref: "02045209114",
  officeAddress:
    "Corringham Court, Corringham Road, London NW11 7BY",
  officeLocation: "Hampstead, London NW3 (visits by appointment)",
  immediateSupportSite: "https://itoldyouso.tech",
  immediateSupportLabel: "itoldyouso.tech"
});

/**
 * Step 2: Define VERTICAL_DEMOS.
 * Provides interactive data for the "A typical morning" simulation. Each entry
 * is one practice type. Every name, figure and reference is invented and is
 * labelled as illustrative on the page.
 *
 * Field meanings:
 * - id: Key used by the tab buttons (data-vertical-tab) and by app.js.
 * - tabLabel: Short label shown on the tab button.
 * - badge: Small uppercase label above the headline.
 * - headline: Practice type, shown as the panel title.
 * - summary: One plain sentence describing the benefit.
 * - stats: Three key figures, each with a tone used for colour coding.
 * - digestTime: Label for the daily summary timing.
 * - queueItems: Three rows, each with priority, client, matter, status, timer
 *   and sourceRef (the document the figure was taken from).
 * - guarantee: Reassurance line about human control.
 */
export const VERTICAL_DEMOS = Object.freeze({
  legal: {
    id: "legal",
    tabLabel: "Barristers & KCs",
    badge: "CHAMBERS & PRIVATE PRACTICE · NW3 / WC2",
    headline: "Barristers, King's Counsel & Arbitrators",
    summary:
      "Find any old opinion in seconds, and see disclosure gaps before " +
      "they cost you a hearing.",
    stats: [
      { label: "Opinions Searchable", value: "20 Years", tone: "gold" },
      { label: "Disclosure Gaps Flagged", value: "3 Missing Periods", tone: "amber" },
      { label: "Data Sent to Public Cloud", value: "None", tone: "emerald" }
    ],
    digestTime: "Private system · Stays in your office",
    queueItems: [
      {
        priority: "FIND A PRECEDENT",
        client: "Your archive of opinions and skeleton arguments",
        matter: "Search: 'trust variation, offshore jurisdiction'",
        status: "Six matching opinions found, with paragraph references",
        timer: "Found in 14 milliseconds",
        sourceRef: "Opinion_2014_Example.docx · Para 34"
      },
      {
        priority: "DISCLOSURE CHECK",
        client: "Bundle of 380 bank statements (illustrative case)",
        matter: "Cross-check of statements and transfers",
        status: "A statement period is missing and one transfer is unexplained",
        timer: "Flagged for review today",
        sourceRef: "Disclosure_Bundle_Example.pdf · Page 77"
      },
      {
        priority: "CLIENT ID CHASER",
        client: "New instruction: trust and source-of-wealth documents",
        matter: "Passport and trust deed checks",
        status: "One document still outstanding; a reminder is ready",
        timer: "Reminder waiting for your approval",
        sourceRef: "Client_Checklist_Example.xlsx"
      }
    ],
    guarantee:
      "Nothing is sent to a client, solicitor or court without your say-so. " +
      "The system finds and prepares; you decide."
  },

  "family-office": {
    id: "family-office",
    tabLabel: "Family Offices",
    badge: "PRIVATE WEALTH & ESTATES · NW3 / W1",
    headline: "Single-Family Offices & Private Trustees",
    summary:
      "Consolidate multi-custodian bank statements, track capital calls, " +
      "and approve confidential supplier disbursements in minutes.",
    stats: [
      { label: "Entities Monitored", value: "14 Trusts & SPVs", tone: "gold" },
      { label: "Capital Calls Pending", value: "£1.2m Due Soon", tone: "amber" },
      { label: "Data Outside Private Vault", value: "Zero", tone: "emerald" }
    ],
    digestTime: "08:30 daily executive digest · Private vault",
    queueItems: [
      {
        priority: "CAPITAL CALL · 5 DAYS",
        client: "Private equity fund investment (illustrative)",
        matter: "Notice of drawdown against secondary liquidity account",
        status: "Drawdown notice verified; cash balance confirmed at private bank",
        timer: "Due in 5 days",
        sourceRef: "Capital_Call_Notice_Fund_IV.pdf · Page 1"
      },
      {
        priority: "TRUST DISTRIBUTION REVIEW",
        client: "Discretionary family settlement (illustrative)",
        matter: "Quarterly beneficiary distribution and tax deduction schedule",
        status: "Trustee resolution drafted for approval; bank transfer pre-staged",
        timer: "Awaiting trustee sign-off",
        sourceRef: "Trustee_Resolution_Draft.docx"
      },
      {
        priority: "ESTATE DISBURSEMENTS",
        client: "Residential property & staff payroll (illustrative)",
        matter: "Monthly contractor invoices and private aircraft maintenance",
        status: "All 22 supplier invoices cross-checked against approved budgets",
        timer: "Reviewed 08:20 today",
        sourceRef: "Estate_Disbursements_Summary.xlsx"
      }
    ],
    guarantee:
      "Your family's assets, trusts, and personal affairs stay inside your " +
      "private office on dedicated hardware. We do not handle funds or " +
      "advise; the system consolidates paperwork."
  },
  estate: {
    id: "estate",
    tabLabel: "Estate Agents",
    badge: "PRIME RESIDENTIAL & COMMERCIAL · NW3 / NW8 / W1",
    headline: "Prime Estate Agents & Property Advisors",
    summary:
      "Accelerate sales progression, cross-check anti-money laundering " +
      "paperwork, and keep tenancy compliance audits in order.",
    stats: [
      { label: "Sales Progression Files", value: "24 Matters", tone: "gold" },
      { label: "AML & Source of Funds Gaps", value: "3 Incomplete", tone: "amber" },
      { label: "Tenancy Safety Certificates", value: "100% In Order", tone: "emerald" }
    ],
    digestTime: "08:15 daily pipeline update · On-premises vault",
    queueItems: [
      {
        priority: "SALES PROGRESSION CHASER",
        client: "Hampstead Village detached residence (£4.2m, illustrative)",
        matter: "Draft contract pack and management replies stalled with seller's solicitor",
        status: "Enquiries unanswered for 11 days; polite escalation drafted for approval",
        timer: "Stalled 11 days",
        sourceRef: "Solicitor_Thread · Enquiries_List.pdf"
      },
      {
        priority: "AML & SOURCE OF FUNDS",
        client: "Purchaser, St John's Wood penthouse (illustrative)",
        matter: "Anti-Money Laundering (AML) and source of wealth verification",
        status: "Bank statement received; overseas trust deed still outstanding",
        timer: "Deposit ready, awaiting deed",
        sourceRef: "Client_AML_Checklist.xlsx"
      },
      {
        priority: "TENANCY STATUTORY COMPLIANCE",
        client: "Belsize Park portfolio (18 managed units, illustrative)",
        matter: "Annual Gas Safety (CP12) and Electrical Installation (EICR) renewals",
        status: "Two certificates expiring in 30 days; contractor booking emails drafted",
        timer: "Expiring in 28 days",
        sourceRef: "Tenancy_Compliance_Register.xlsx"
      }
    ],
    guarantee:
      "We track compliance dates, summarise conveyancing correspondence, " +
      "and draft chasers. We never communicate with buyers, vendors, or " +
      "solicitors without your explicit instruction."
  },

  insurance: {
    id: "insurance",
    tabLabel: "Insurance Brokers",
    badge: "COMMERCIAL & PRIVATE BROKERAGE · NW3 / EC3",
    headline: "Commercial & Private Client Insurance Brokers",
    summary:
      "Track renewal dates 90 days out, catch changes in underwriter " +
      "policy wording, and chase missing client schedules automatically.",
    stats: [
      { label: "Renewals Under Review", value: "12 Policies", tone: "gold" },
      { label: "Wording Alterations Flagged", value: "2 Clauses", tone: "amber" },
      { label: "Data Sent to Public Cloud", value: "None", tone: "emerald" }
    ],
    digestTime: "08:00 daily summary · Stays on your machine",
    queueItems: [
      {
        priority: "RENEWAL · 6 DAYS",
        client: "Commercial property portfolio (illustrative)",
        matter: "Annual policy renewal with underwriter's amended wording",
        status: "Wording received; two changed warranty clauses flagged for review",
        timer: "Renewal in 6 days",
        sourceRef: "Outlook thread · Endorsement PDF, Clause 14.2"
      },
      {
        priority: "VALUATION CHASER",
        client: "Private client, fine art schedule (illustrative)",
        matter: "Independent valuation needed before Lloyd's syndicate binds risk",
        status: "Polite chaser drafted for your approval to send to client PA",
        timer: "Waiting 4 days",
        sourceRef: "Attachment: Valuation_Schedule.pdf"
      },
      {
        priority: "CLAIMS CORRESPONDENCE",
        client: "Water ingress claim, Hampstead residential block (illustrative)",
        matter: "Loss adjuster report cross-checked against original policy excess",
        status: "Coverage confirmed; £250 excess verified against policy terms",
        timer: "Reviewed 08:14 today",
        sourceRef: "Loss_Adjuster_Report_Final.pdf · Page 4"
      }
    ],
    guarantee:
      "We organise paperwork, track renewal dates, and prepare draft " +
      "chasers. We do not provide regulated insurance advice, and no " +
      "message leaves your office without your approval."
  },

  stockbrokers: {
    id: "stockbrokers",
    tabLabel: "Stockbrokers & Wealth",
    badge: "WEALTH MANAGEMENT & BROKING · THE CITY / MAYFAIR",
    headline: "Stockbrokers, Investment Managers & Family Wealth",
    summary:
      "Contract notes matched against custodian feeds, corporate actions " +
      "tracked, and cash reconciliations verified quietly on-site.",
    stats: [
      { label: "Contract Notes Matched", value: "142 Notes", tone: "gold" },
      { label: "Custodian Breaks", value: "0 Breaks", tone: "emerald" },
      { label: "Corporate Actions Approaching", value: "1 Action", tone: "amber" }
    ],
    digestTime: "07:45 morning reconciliation · Local installation",
    queueItems: [
      {
        priority: "CONTRACT NOTE MATCHING",
        client: "Institutional execution and custody feeds (illustrative)",
        matter: "Previous business day equity and fixed-income settlement match",
        status: "All 142 contract notes verified against custodian broker logs",
        timer: "Completed 07:45 today",
        sourceRef: "Custodian_Feed_Matched.csv"
      },
      {
        priority: "CORPORATE ACTION · 48 HOURS",
        client: "Discretionary portfolio holdings (illustrative)",
        matter: "Rights issue election notification across 28 client sub-accounts",
        status: "Summary memo prepared showing election options and client cash balances",
        timer: "Election deadline in 2 days",
        sourceRef: "Corporate_Action_Circular.pdf · Page 2"
      },
      {
        priority: "SUITABILITY FILE CHECK",
        client: "Mandate renewal: offshore trust account (illustrative)",
        matter: "Annual risk profile and wealth verification review",
        status: "All documentation complete; compliance sign-off pack drafted",
        timer: "Waiting for partner review",
        sourceRef: "Mandate_Annual_Review.docx"
      }
    ],
    guarantee:
      "Our software operates entirely within your walls on dedicated local " +
      "hardware. We do not handle funds or give investment advice; the " +
      "system automates documentation and reconciliation."
  },

  accountants: {
    id: "accountants",
    tabLabel: "Accountants & Tax",
    badge: "CHARTERED PRACTICE & TAX · NW3 / CITY",
    headline: "Chartered Accountants & Tax Advisers",
    summary:
      "Cross-check client accounts against statutory deadlines, catch " +
      "ledger anomalies, and prepare self-assessment chasers automatically.",
    stats: [
      { label: "Client Files Monitored", value: "85 Entities", tone: "gold" },
      { label: "Filing Deadline Alerts", value: "4 Approaching", tone: "amber" },
      { label: "Ledger Discrepancies", value: "2 To Reconcile", tone: "emerald" }
    ],
    digestTime: "08:00 daily practice briefing · Local hardware",
    queueItems: [
      {
        priority: "FILING DEADLINE · 14 DAYS",
        client: "Consultancy partnership (illustrative)",
        matter: "Corporation tax return and statutory accounts submission",
        status: "Draft accounts balanced; director confirmation statement pending",
        timer: "Deadline in 14 days",
        sourceRef: "Draft_Statutory_Accounts_2025.xlsx"
      },
      {
        priority: "MISSING DIVIDEND VOUCHERS",
        client: "High-earner Self-Assessment bundle (illustrative)",
        matter: "Foreign dividend income cross-check against custodian vouchers",
        status: "Two overseas dividend vouchers missing; polite chaser email drafted",
        timer: "Waiting 6 days",
        sourceRef: "Self_Assessment_Checklist.xlsx"
      },
      {
        priority: "HMRC COMPLIANCE NOTICE",
        client: "Property management company (illustrative)",
        matter: "Quarterly VAT returns reconciliation against HMRC gateway",
        status: "Quarterly VAT ledgers matched against HMRC gateway submission",
        timer: "Verified 07:50 today",
        sourceRef: "HMRC_Gateway_Receipt_Q3.pdf"
      }
    ],
    guarantee:
      "We organise records, track statutory deadlines, and prepare draft " +
      "schedules. We do not provide statutory audit or regulated tax advice; " +
      "the system automates preparation for your sign-off."
  },

  "it-support": {
    id: "it-support",
    tabLabel: "IT & Software Support",
    badge: "MANAGED SERVICES & SOFTWARE SUPPORT · NW3 / CITY",
    headline: "IT Support Engineers & Managed Service Providers",
    summary:
      "Turn ticket noise into a clear incident picture: affected system, " +
      "symptom, error code, severity and next action, with renewals tracked.",
    stats: [
      { label: "Tickets Triaged Today", value: "38 Tickets", tone: "gold" },
      { label: "Licences Expiring Soon", value: "3 Renewals", tone: "amber" },
      { label: "Client Data Sent to Cloud", value: "None", tone: "emerald" }
    ],
    digestTime: "07:45 support briefing · On-premises hardware",
    queueItems: [
      {
        priority: "P1 INCIDENT · SERVICE DOWN",
        client: "Client line-of-business application (illustrative)",
        matter: "Outlook and Microsoft 365 sign-in failing for the whole office",
        status: "Symptom, error code and affected users extracted; cause marked unproven",
        timer: "Escalated 07:42 today",
        sourceRef: "Ticket_INC-10457.eml"
      },
      {
        priority: "LICENCE RENEWAL · 21 DAYS",
        client: "Managed service agreement (illustrative)",
        matter: "Microsoft 365 and endpoint protection renewal dates",
        status: "Renewal quote requested; three unused seats flagged",
        timer: "Renewal in 21 days",
        sourceRef: "Licence_Register_2026.xlsx"
      },
      {
        priority: "ROOT CAUSE REVIEW",
        client: "Backup and recovery service (illustrative)",
        matter: "Nightly backup failing on two servers",
        status: "Error code quoted; recovery point objective at risk",
        timer: "RCA due before Friday",
        sourceRef: "Backup_Job_Log_2026-11-12.csv"
      }
    ],
    guarantee:
      "Ticket content, client credentials and infrastructure detail stay on " +
      "your own hardware. The system extracts and prepares; you approve the " +
      "fix, the reply and the change."
  },

talent: {
    id: "talent",
    tabLabel: "Authors, Composers & Talent",
    badge: "MEDIA, PUBLISHING & TALENT · NW3 / SOHO",
    headline: "Composers, Authors, Actors & Creative Talent",
    summary:
      "Reconcile complex royalty statements, verify broadcast residuals, " +
      "and track publishing and commission deliverable deadlines.",
    stats: [
      { label: "Royalty Statements Matched", value: "22 Reports", tone: "gold" },
      { label: "Unmatched Residual Items", value: "2 To Review", tone: "amber" },
      { label: "Data Outside Private Study", value: "Zero", tone: "emerald" }
    ],
    digestTime: "08:15 talent digest · On-premises hardware",
    queueItems: [
      {
        priority: "ROYALTY STATEMENT MATCH",
        client: "PRS & streaming collection statements (illustrative)",
        matter: "Reconciled against catalogue writer shares and publisher splits",
        status: "Twenty works matched; two foreign streaming statements flagged",
        timer: "Reviewed 08:10 today",
        sourceRef: "PRS_Distribution_Statement_Q3.pdf · Page 4"
      },
      {
        priority: "EQUITY RESIDUAL AUDIT",
        client: "Television drama broadcast repeat fees (illustrative)",
        matter: "Residual remittance matched against contract agreement and commission",
        status: "UK terrestrial repeat verified; foreign syndication fee pending",
        timer: "Residual check complete",
        sourceRef: "Talent_Agency_Remittance.pdf · Section B"
      },
      {
        priority: "PUBLISHER ROYALTY & DEADLINE",
        client: "Literary estate & manuscript delivery (illustrative)",
        matter: "Publisher semi-annual statement and translation rights schedule",
        status: "Domestic sales matched; manuscript delivery window flagged",
        timer: "Delivery due in 14 days",
        sourceRef: "Publishing_Contract_Schedule.docx"
      }
    ],
    guarantee:
      "Your catalogues, writer splits, agency contracts, and private banking " +
      "affairs remain entirely on your own local hardware. We do not negotiate " +
      "contracts or collect fees; the system automates documentation."
  },

  galleries: {
    id: "galleries",
    tabLabel: "Art Galleries & Fine Art",
    badge: "GALLERIES, DEALERS & ESTATES · NW3 / MAYFAIR",
    headline: "Commercial Art Galleries, Dealers & Artist Estates",
    summary:
      "Track consignment sales, cross-check provenance certificates, " +
      "and reconcile artist resale rights and exhibition loan returns.",
    stats: [
      { label: "Consigned Artworks", value: "36 Active", tone: "gold" },
      { label: "Provenance Discrepancies", value: "1 Missing History", tone: "amber" },
      { label: "Data Outside Private Gallery", value: "Zero", tone: "emerald" }
    ],
    digestTime: "08:30 gallery briefing · Sovereign hardware",
    queueItems: [
      {
        priority: "CONSIGNMENT SALE · 50/50 SPLIT",
        client: "Contemporary painter solo exhibition (illustrative)",
        matter: "Exhibition sales log cross-checked against gallery split agreement",
        status: "Two sales matched; net artist payout and VAT schedule verified",
        timer: "Exhibition closing in 4 days",
        sourceRef: "Consignment_Agreement_2025.pdf · Clause 4.2"
      },
      {
        priority: "PROVENANCE & CERTIFICATE CHECK",
        client: "Secondary market resale, modernist sculpture (illustrative)",
        matter: "Certificate of Authenticity (COA) and exhibition provenance trail",
        status: "Provenance gaps resolved; 1982 gallery receipt matched to cast mark",
        timer: "Sale agreed, awaiting export licence",
        sourceRef: "Provenance_Dossier_Cast_IV.pdf · Page 2"
      },
      {
        priority: "ARTIST'S RESALE RIGHT (ARR)",
        client: "DACS collection society remittance (illustrative)",
        matter: "Secondary auction sales report checked against royalty threshold",
        status: "Three UK auction sales verified; statutory royalty calculated",
        timer: "Remittance statement reviewed today",
        sourceRef: "DACS_Royalty_Statement_Q3.pdf"
      }
    ],
    guarantee:
      "Your collectors list, consignment terms, provenance archives, and " +
      "artist splits stay on your private local hardware. We do not value " +
      "art or negotiate sales; the system automates records and agreements."
  },

  medical: {
    id: "medical",
    tabLabel: "Surgeons & Consultants",
    badge: "CONSULTANT PRACTICE · HARLEY ST / NW3",
    headline: "Surgeons, Consultants & Expert Witnesses",
    summary:
      "Long medical bundles become a dated chronology, and underpaid " +
      "private procedures are flagged for recovery.",
    stats: [
      { label: "Bundle Read On-Site", value: "2,140 Pages", tone: "gold" },
      { label: "Weekend Hours Saved", value: "12.5 Hours", tone: "emerald" },
      { label: "Possible Underpayment", value: "£4,850", tone: "amber" }
    ],
    digestTime: "100% on-premises · Nothing leaves your study",
    queueItems: [
      {
        priority: "CHRONOLOGY READY",
        client: "Medico-legal bundle (illustrative case)",
        matter: "2,140 pages of records, dated and in order",
        status: "148 events listed, each linked to its page number",
        timer: "Ready in 11 minutes",
        sourceRef: "Bundle_Vol1_to_4.pdf · Pages 14, 89, 412"
      },
      {
        priority: "UNDERPAYMENT ALERT",
        client: "Private theatre list against insurer payment (illustrative)",
        matter: "Three procedures paid below the agreed amount",
        status: "A code mismatch between invoice and remittance is flagged",
        timer: "£1,920 claim draft ready",
        sourceRef: "Remittance_Example.pdf vs Theatre_List_Example.xlsx"
      },
      {
        priority: "VOICE NOTE",
        client: "Post-clinic dictation (four patients, illustrative)",
        matter: "Referral letters and insurer requests",
        status: "Four draft letters prepared in your usual format",
        timer: "Waiting for your sign-off",
        sourceRef: "Dictation_Example.wav → draft Word files"
      }
    ],
    guarantee:
      "Patient records are read on dedicated, encrypted hardware in your " +
      "study or clinic. No patient data is uploaded to public cloud AI."
  }
});

/**
 * Step 3: Define CONSULTANCY_PRICING.
 * Holds the canonical consultancy-led pricing model mirrored verbatim inside
 * the #pricing section, JSON-LD, FAQ, and AI crawler documents. Hardware is
 * purchased separately and owned outright by the client practice.
 */
export const CONSULTANCY_PRICING = Object.freeze({
  eyebrow: "EXPERT CONSULTANCY · FACE TO FACE IN LONDON",
  title: "A seasoned specialist building a custom system for your office",
  price: "£5,000 – £10,000",
  subtitle: "Consultancy + separate hardware",
  summary:
    "As a practical guide, a typical private email classification and daily " +
    "triage system costs £5,000 to £10,000 in consultancy fees, plus hardware.",
  hardwareNote:
    "The office hardware (such as a compact mini workstation) is " +
    "separate—purchased directly by your practice in your own company's name " +
    "from a United Kingdom supplier, so you own the physical machine outright " +
    "from day one.",
  expansionNote:
    "For most offices, this initial system is simply the first step. Once " +
    "your private workstation is running inside your office, it becomes a " +
    "sovereign foundation that unlocks an unlimited number of local " +
    "AI-automated features—with more capabilities to come as your needs grow.",
  highlights: [
    {
      heading: "Experienced business and technology professional",
      detail:
        "Over 17 years engineering critical financial and operational " +
        "systems—now designing and building a custom private Artificial " +
        "Intelligence (AI) solution around how your office actually works."
    },
    {
      heading: "Someone you physically meet in person",
      detail:
        "Most of our discovery, design, and rollout discussions happen in " +
        "person at your office or over coffee in North West London and the " +
        "City—never handed off to anonymous offshore teams or ticket queues."
    },
    {
      heading: "Complex requirements, spoken in plain English",
      detail:
        "Experienced at untangling genuinely difficult workflows, legacy " +
        "files, edge cases, and compliance boundaries while explaining every " +
        "decision in clear, plain English."
    },
    {
      heading: "Your privacy taken seriously",
      detail:
        "Every architecture choice keeps confidential client, patient, and " +
        "commercial records strictly inside your own walls behind an " +
        "air-gapped barrier."
    },
    {
      heading: "Seen through to live rollout without giving up",
      detail:
        "End-to-end persistence from first conversation through " +
        "installation, testing, and team handover until the system runs " +
        "quietly and reliably every day."
    }
  ]
});
