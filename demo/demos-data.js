/**
 * ============================================================================
 * FILE: demo/demos-data.js
 * ============================================================================
 *
 * PURPOSE:
 * Immutable synthetic British office datasets powering workflows 2-8 inside
 * the interactive /demo/ suite (Zero-Touch CRM, Ask Your Archive, Payment
 * Fraud & Compliance Guardrails, Accounts & Multi-Currency Reconciliation,
 * Thread Briefings & Missing-Details Chaser, Voice-to-Briefing, and Guided
 * Form Auto-Fill).
 *
 * WHAT THIS FILE IS NOT FOR:
 * - Does not contain real client, patient, company, or personal records.
 * - Does not modify or duplicate demo/data.js (Email Triage dataset).
 *
 * INVARIANTS:
 * 1. Every email domain uses the reserved .example TLD.
 * 2. Every phone number uses Ofcom drama ranges (020 7946 0xxx / 07700 900xxx).
 * 3. Every comment wraps at or below 80 columns in British English.
 * ============================================================================
 */
(function () {
  "use strict";

  var WORKFLOWS = [
    {
      id: "triage",
      shortTitle: "Email Triage",
      fullTitle: "1. Email Triage & Dictionary",
      badge: "01",
      subtitle: "Sort emails across 250 UK practice terms"
    },
    {
      id: "crm",
      shortTitle: "Zero-Touch CRM",
      fullTitle: "2. Zero-Touch CRM",
      badge: "02",
      subtitle: "Self-updating contacts & matter memory"
    },
    {
      id: "archive",
      shortTitle: "Ask Archive",
      fullTitle: "3. Ask Your Archive",
      badge: "03",
      subtitle: "Exact document citations & zero guessing"
    },
    {
      id: "guardrails",
      shortTitle: "Fraud Guard",
      fullTitle: "4. Fraud & Compliance Guardrails",
      badge: "04",
      subtitle: "Bank-change & data-leak checks"
    },
    {
      id: "accounts",
      shortTitle: "FX Accounts",
      fullTitle: "5. Accounts & FX Reconciliation",
      badge: "05",
      subtitle: "GBP/USD/EUR/NOK matching & chasers"
    },
    {
      id: "threads",
      shortTitle: "Thread & Gaps",
      fullTitle: "6. Thread Brief & Missing Details",
      badge: "06",
      subtitle: "Executive brief & polite chaser draft"
    },
    {
      id: "voice",
      shortTitle: "Voice Memo",
      fullTitle: "7. Voice Note to Letter & Diary",
      badge: "07",
      subtitle: "Formal letter, tasks & Outlook invite"
    },
    {
      id: "forms",
      shortTitle: "Form Auto-Fill",
      fullTitle: "8. Instant Form Auto-Fill",
      badge: "08",
      subtitle: "Source-linked fill with sign-off lock"
    }
  ];

  // --------------------------------------------------------------------------
  // Workflow 2: Zero-Touch CRM (Contacts & Matter Memory)
  // --------------------------------------------------------------------------
  var CRM_DATA = {
    contacts: [
      {
        id: "eleanor-vance",
        name: "Eleanor Vance",
        role: "Managing Partner",
        company: "Meridian Holdings Ltd",
        email: "eleanor.vance@meridian-holdings.example",
        phone: "020 7946 0182",
        mobile: "",
        matter: "ENG-204",
        retainer: "\u00a342,500 p.a.",
        renewal: "31 March 2027 (60-day notice window)",
        linked: ["Thomas Reid (Internal Associate)"],
        triggers: ["Retainer renewal review: 30 January 2027"],
        actions: [
          {
            text: "Confirm Q1 renewal fee cap ahead of partners' review",
            due: "22 Jan 2027",
            done: false
          }
        ],
        timeline: [
          {
            date: "11 Dec 2026",
            note: "Telephone note: discussed quarterly board attendance."
          },
          {
            date: "03 Jun 2026",
            note: "Counterpart lease filed for 18 Fitzjohns Yard, NW3 0ZZ."
          },
          {
            date: "14 Jan 2026",
            note: "Signed master engagement letter (Ref ENG-204)."
          }
        ]
      },
      {
        id: "alastair-kerr",
        name: "Alastair Kerr",
        role: "Finance Director",
        company: "Caledonian North Sea Exploration Ltd",
        email: "alastair.kerr@caledonian-northsea.example",
        phone: "020 7946 0419",
        mobile: "",
        matter: "CN-2026",
        retainer: "\u00a32,478,660 FY 2025/26",
        renewal: "30 April 2027",
        linked: ["Offshore Billing Desk (London EC2)"],
        triggers: ["FX collar proposal due before April renewal"],
        actions: [
          {
            text: "Resolve \u00a318,450 USD shortfall on CN-2026-07",
            due: "18 Jan 2027",
            done: false
          },
          {
            text: "Present quarterly GBP collar options for renewal",
            due: "05 Feb 2027",
            done: false
          }
        ],
        timeline: [
          {
            date: "18 Dec 2026",
            note: "14 FY 2025/26 invoices reconciled across GBP/USD/EUR/NOK."
          },
          {
            date: "09 Nov 2026",
            note: "EUR supplier invoice matching discussed by email."
          }
        ]
      },
      {
        id: "sanjay-patel",
        name: "Dr Sanjay Patel",
        role: "Senior Consultant",
        company: "Northbridge Clinic",
        email: "s.patel@northbridge-clinic.example",
        phone: "020 7946 0735",
        mobile: "",
        matter: "ML-8842",
        retainer: "Per-instruction basis",
        renewal: "Rolling clinic panel",
        linked: ["Clinic Secretary Desk"],
        triggers: ["Part 35 chronology filing deadline: 15 Jan 2027"],
        actions: [
          {
            text: "Finalise Part 35 medico-legal chronology for review",
            due: "15 Jan 2027",
            done: false
          }
        ],
        timeline: [
          {
            date: "15 Dec 2026",
            note: "2,140-page bundle indexed locally with page references."
          }
        ]
      },
      {
        id: "hannah-lindholm",
        name: "Hannah Lindholm",
        role: "Senior Clerk",
        company: "Aldgate Chambers",
        email: "clerks@aldgate-chambers.example",
        phone: "020 7946 0904",
        mobile: "",
        matter: "TC-2026-418",
        retainer: "Chambers brief schedule",
        renewal: "Pre-Trial Review pending",
        linked: ["Temple Relay Clerks Inbox"],
        triggers: ["Pre-Trial Review listing window: Feb 2027"],
        actions: [
          {
            text: "Circulate skeleton argument check ahead of PTR",
            due: "29 Jan 2027",
            done: false
          }
        ],
        timeline: [
          {
            date: "12 Dec 2026",
            note: "Late disclosure bundle gap memo logged against TC-2026-418."
          }
        ]
      }
    ],
    ingests: [
      {
        id: "ingest-meridian",
        targetId: "eleanor-vance",
        label: "Ingest Email #1: Meridian Retainer & Break Clause",
        rawFrom: "Eleanor Vance <eleanor.vance@meridian-holdings.example>",
        rawCc: "Rory Gallagher <rory.gallagher@meridian-holdings.example>",
        rawDate: "Today, 09:18",
        rawSubject: "Re: ENG-204 renewal terms & 18 Fitzjohns Yard",
        rawBody:
          "Thanks for meeting yesterday. We are happy to approve the revised " +
          "\u00a348,000 p.a. retainer cap provided two quarterly board " +
          "attendances are included. Please note Rory Gallagher (Head of " +
          "Property) is handling the 18 Fitzjohns Yard 6-month lease break " +
          "notice — strict written deadline 31 March 2027. Could we have " +
          "the updated engagement letter by Friday 17:00?\n\n" +
          "Eleanor Vance · Managing Partner\n" +
          "Direct: 020 7946 0182 | Mobile: 07700 900412",
        rawQuoted:
          "--- Quoted reply stripped automatically (prevents cross-linking) ---\n" +
          "On 11 Dec 2026, Archive Bot wrote: Old signature 020 7946 0000 " +
          "ignored.",
        updates: {
          mobile: "07700 900412",
          retainer: "\u00a348,000 p.a.",
          addLinked: "Rory Gallagher (Head of Property)",
          addTrigger: "Lease break deadline: 31 March 2027 (6 months' notice)",
          addAction: {
            text: "Issue updated ENG-204 letter reflecting \u00a348,000 cap",
            due: "Friday 17:00",
            done: false
          },
          addTimeline: {
            date: "Today 09:18",
            note: "Email ingested: retainer updated, mobile captured, Rory " +
              "Gallagher linked, quoted chain stripped."
          },
          badges: [
            "Mobile: 07700 900412 (NEW)",
            "Retainer: \u00a342,500 \u2192 \u00a348,000 p.a. (UPDATED)",
            "Linked: Rory Gallagher (NEW)",
            "Trigger: 31 March 2027 break notice (NEW)"
          ]
        }
      },
      {
        id: "ingest-caledonian",
        targetId: "alastair-kerr",
        label: "Ingest Email #2: Caledonian Oslo Treasury Update",
        rawFrom: "Alastair Kerr <alastair.kerr@caledonian-northsea.example>",
        rawCc: "Maren Solberg <m.solberg@caledonian-northsea.example>",
        rawDate: "Today, 11:04",
        rawSubject: "Aberdeen visit & NOK invoice CN-2026-11",
        rawBody:
          "Quick update before I fly up to Aberdeen (14-15 January). I have " +
          "copied Maren Solberg, our Oslo Treasury Lead, so NOK invoicing " +
          "goes directly to her desk. She expects to clear CN-2026-11 " +
          "(NOK 1,620,000) by next Thursday.\n\n" +
          "Alastair Kerr · Finance Director · 020 7946 0419",
        rawQuoted:
          "--- Quoted reply stripped automatically ---\n" +
          "Invoice ref 20260419 filtered (not misread as phone number).",
        updates: {
          addLinked: "Maren Solberg (Oslo Treasury Lead)",
          addTrigger: "Aberdeen site visit: 14-15 January 2027",
          addAction: {
            text: "Confirm CN-2026-11 NOK settlement received from Oslo",
            due: "Next Thursday",
            done: false
          },
          addTimeline: {
            date: "Today 11:04",
            note: "Email ingested: Maren Solberg linked, invoice ref ignored " +
              "as phone number."
          },
          badges: [
            "Linked: Maren Solberg — Oslo Treasury (NEW)",
            "Trigger: Aberdeen visit 14-15 Jan (NEW)",
            "Action: Check CN-2026-11 clearance (NEW)"
          ]
        }
      }
    ]
  };

  // --------------------------------------------------------------------------
  // Workflow 3: Ask Your Archive (Cited Q&A & Honest Refusal)
  // --------------------------------------------------------------------------
  var ARCHIVE_DATA = {
    docs: [
      {
        id: "doc1",
        code: "Doc 1",
        filename: "Lease_18_Fitzjohns_Yard_2022.pdf",
        meta: "28 pp. · Commercial Lease · Meridian Holdings Ltd · Indexed today",
        refLabel: "Doc 1 \u00b7 p.19, Cl. 14.2",
        before:
          "Clause 6.1 (Rent): Annual principal rent of \u00a394,000 plus VAT, " +
          "payable quarterly in advance on the usual English quarter days. " +
          "Upward-only open-market rent review falls on 30 September 2027.",
        highlight:
          "Clause 14.2 (Tenant Break Option): The Tenant may determine this " +
          "lease on 30 September 2027 by serving not less than six (6) " +
          "months' prior written notice (strictly on or before 31 March " +
          "2027), conditional upon vacant possession and no arrears of " +
          "principal rent.",
        after:
          "Clause 14.3: Any notice under Clause 14.2 shall be delivered by " +
          "hand or recorded post to the Landlord's registered office."
      },
      {
        id: "doc2",
        code: "Doc 2",
        filename: "ENG-204_Meridian_Retainer.pdf",
        meta: "19 pp. · Master Retainer & Fee Agreement · Indexed today",
        refLabel: "Doc 2 \u00b7 p.14, Cl. 11.3",
        before:
          "Clause 11.1 (Scope): Covers ongoing London corporate, lease, " +
          "and governance advisory work excluding contested litigation.",
        highlight:
          "Clause 11.3 (Renewal & Fee Cap): Annual retainer capped at " +
          "\u00a342,500 excluding counsel fees and disbursements. Renews " +
          "automatically for 12 months on 31 March 2027 unless either party " +
          "gives sixty (60) days' prior written notice (30 January 2027). " +
          "Aggregate liability cap \u00a32,000,000; 14-day settlement terms.",
        after:
          "Clause 12.1: Confidential material shall remain inside UK borders."
      },
      {
        id: "doc3",
        code: "Doc 3",
        filename: "Partners_Minutes_Q4_2026.pdf",
        meta: "11 pp. · Practice Management Minutes · Indexed today",
        refLabel: "Doc 3 \u00b7 p.6, Item 4.2",
        before:
          "Item 4.1 (Cyber Insurance Renewal): Underwriters noted strong " +
          "support for local air-gapped processing and offline backups.",
        highlight:
          "Item 4.2 (Payment Verification Policy): Staff must complete a " +
          "mandatory voice call-back to a pre-recorded directory number " +
          "before acting on any supplier or client bank-detail change, or " +
          "authorising any transfer exceeding \u00a35,000.",
        after:
          "Item 6.1 (Capital Approval): Approved \u00a318,500 budget for " +
          "dedicated on-site workstation and UPS hardware."
      },
      {
        id: "doc4",
        code: "Doc 4",
        filename: "Caledonian_FY2526_Invoices.xlsx",
        meta: "3 sheets · 14 Local Invoices · Indexed today",
        refLabel: "Doc 4 \u00b7 Sheet 2, Row 7",
        before:
          "Sheet 1, Row 19 (Summary): Total FY 2025/26 billings \u00a32,478,660 " +
          "— GBP \u00a3412,500 (16.6%), USD \u00a31,118,560 eq. (45.1%), " +
          "EUR \u00a3583,100 eq. (23.5%), NOK \u00a3364,500 eq. (14.7%).",
        highlight:
          "Sheet 2, Row 7 (Settlement Days): NOK invoices averaged 49 days " +
          "to settle — the slowest currency across the ledger. Recommended " +
          "adding a 4% FX band clause and 30-day cap at April renewal.",
        after:
          "Sheet 3: Duplicate invoice CN-2026-09B (\u20ac41,200) quarantined " +
          "and excluded from revenue totals."
      },
      {
        id: "doc5",
        code: "Doc 5",
        filename: "FA-2026-90_Endorsement_03.pdf",
        meta: "7 pp. · Fine Art & Specie Policy · Belsize Gallery · Indexed",
        refLabel: "Doc 5 \u00b7 p.4, Schedule B",
        before:
          "Schedule A: Standard premises limit remains \u00a32,000,000 at " +
          "22 Belsize Courtyard, Hampstead NW3 0XX.",
        highlight:
          "Schedule B (Transit Extension): Single-conveyance transit limit " +
          "increased from \u00a3150,000 to \u00a3250,000, strictly subject " +
          "to a dual-driver NSI Gold-approved fine-art courier and updated " +
          "intruder alarm certificate delivered by 15 January 2027.",
        after:
          "Exclusions: Unattended overnight road stops remain excluded."
      }
    ],
    prompts: [
      {
        id: "deadlines",
        label: "Notice deadlines before 31 March 2027?",
        query: "What notice deadlines fall before 31 March 2027?",
        found: true,
        keywords: ["notice", "deadline", "march", "break", "lease", "retainer"],
        answer:
          "Two separate notice deadlines apply before 31 March 2027: " +
          "(1) Meridian Holdings must serve 6 months' written notice on or " +
          "before 31 March 2027 to exercise the 18 Fitzjohns Yard break " +
          "option (30 September 2027); and (2) the ENG-204 retainer requires " +
          "60 days' prior written notice (by 30 January 2027) to prevent " +
          "automatic 12-month renewal.",
        citations: ["doc1", "doc2"]
      },
      {
        id: "bank-policy",
        label: "Office policy on bank-detail changes?",
        query: "What is our office policy on supplier bank changes?",
        found: true,
        keywords: ["bank", "supplier", "policy", "payment", "change", "call"],
        answer:
          "Under Q4 2026 Partners' Minutes, any supplier or client " +
          "bank-detail change—or any transfer above \u00a35,000—requires a " +
          "mandatory voice call-back to a pre-recorded directory number " +
          "before payment is authorised.",
        citations: ["doc3"]
      },
      {
        id: "art-transit",
        label: "Can we ship a \u00a3185,000 painting?",
        query: "Can Belsize Gallery ship a \u00a3185,000 painting under cover?",
        found: true,
        keywords: ["belsize", "painting", "ship", "transit", "cover", "185"],
        answer:
          "Yes—Endorsement 03 raises the single-conveyance transit limit to " +
          "\u00a3250,000, covering the \u00a3185,000 value, provided you " +
          "use a dual-driver NSI Gold-approved fine-art courier and supply " +
          "the updated intruder alarm certificate by 15 January 2027.",
        citations: ["doc5"]
      },
      {
        id: "slow-fx",
        label: "Slowest currency for Caledonian?",
        query: "Which currency caused the slowest settlement for Caledonian?",
        found: true,
        keywords: ["currency", "slowest", "nok", "caledonian", "settlement"],
        answer:
          "Norwegian Krone (NOK) averaged 49 days to settle—the slowest " +
          "currency across FY 2025/26—representing 14.7% (\u00a3364,500 " +
          "eq.) of Caledonian's \u00a32,478,660 total. The workbook notes " +
          "adding a 4% FX band clause and 30-day cap at renewal.",
        citations: ["doc4"]
      },
      {
        id: "missing-record",
        label: "Singapore lease or crypto policy?",
        query: "Do we have a Singapore lease or cryptocurrency policy?",
        found: false,
        keywords: ["singapore", "crypto", "cryptocurrency", "bitcoin"],
        answer:
          "No supporting record found in your 5 indexed documents. The " +
          "system refuses to guess when evidence is missing. Checked: " +
          "leases, retainers, Q4 minutes, invoice schedules, and fine-art " +
          "endorsements.",
        citations: []
      }
    ]
  };

  // --------------------------------------------------------------------------
  // Workflow 4: Payment Fraud & Compliance Guardrails
  // --------------------------------------------------------------------------
  var GUARDRAILS_DATA = {
    verifiedMaster: {
      "caledonian-northsea.example": {
        payee: "Caledonian North Sea Exploration Ltd",
        sortCode: "00-00-14",
        account: "00004821",
        phone: "020 7946 0419",
        since: "2023"
      },
      "hampstead-facilities.example": {
        payee: "Hampstead Facilities Ltd",
        sortCode: "00-00-31",
        account: "00007712",
        phone: "020 7946 0311",
        since: "2021"
      }
    },
    scenarios: [
      {
        id: "bec-fraud",
        label: "Bank-Change Fraud (\u00a384,200)",
        direction: "Inbound",
        from: "accounts@caledonian-northsea-uk.example",
        replyTo: "settlements.kerr@northsea-billing-portal.example",
        to: "accounts@your-practice.example",
        subject: "URGENT: Updated Settlement Account for Inv #CN-2026-14 (\u00a384,200)",
        payee: "Caledonian Offshore Clearing Ltd",
        sortCode: "00-00-99",
        account: "00001948",
        iban: "GB00TEST00009900001948",
        attachment: "CN-2026-14_Bank_Update.pdf",
        body:
          "I am travelling between Aberdeen and Stavanger and unreachable by " +
          "telephone. Our auditors require \u00a384,200 settled to the new " +
          "clearing account below before 15:00 today so drilling permits are " +
          "not delayed. Please treat discreetly."
      },
      {
        id: "clean-invoice",
        label: "Genuine Supplier (\u00a31,920)",
        direction: "Inbound",
        from: "billing@hampstead-facilities.example",
        replyTo: "billing@hampstead-facilities.example",
        to: "accounts@your-practice.example",
        subject: "Quarterly Premises Maintenance Invoice #HF-8821 (\u00a31,920 + VAT)",
        payee: "Hampstead Facilities Ltd",
        sortCode: "00-00-31",
        account: "00007712",
        iban: "GB00TEST00003100007712",
        attachment: "HF-8821_Quarterly_Maintenance.pdf",
        body:
          "Please find attached our routine quarterly maintenance invoice " +
          "for \u00a31,920 plus VAT on standard 30-day terms. Bank details " +
          "remain unchanged from 2021."
      },
      {
        id: "data-leak",
        label: "Misdirected Draft Attachment",
        direction: "Outbound",
        from: "associate@your-practice.example",
        replyTo: "associate@your-practice.example",
        to: "external.digest@city-bulletin-demo.example",
        subject: "Fwd: Meridian Holdings Q4 Summary",
        payee: "N/A (outbound correspondence)",
        sortCode: "",
        account: "",
        iban: "",
        attachment: "Meridian_Holdings_Shareholder_Schedule_DRAFT.xlsx",
        body:
          "Sharing the Q4 summary table ahead of Thursday's discussion."
      }
    ]
  };

  // --------------------------------------------------------------------------
  // Workflow 5: Accounts, Remittances & Multi-Currency Reconciliation
  // --------------------------------------------------------------------------
  var ACCOUNTS_DATA = {
    client: "Caledonian North Sea Exploration Ltd",
    period: "FY 2025/26 (14 local invoices)",
    totalGbp: 2478660,
    nonGbpGbp: 2066160,
    nonGbpPct: 83.4,
    currencies: [
      { code: "GBP", gbp: 412500, pct: 16.6, note: "3 invoices · 61.2% margin" },
      { code: "USD", gbp: 1118560, pct: 45.1, note: "5 invoices · FX £0.80" },
      { code: "EUR", gbp: 583100, pct: 23.5, note: "3 invoices · 58.4% margin" },
      { code: "NOK", gbp: 364500, pct: 14.7, note: "3 invoices · 49-day avg" }
    ],
    ageing: [
      { band: "0-30 days", amount: "\u00a32,254,160", pct: 91 },
      { band: "31-60 days", amount: "\u00a3121,500", pct: 5 },
      { band: "61-90 days", amount: "\u00a318,450", pct: 1 },
      { band: "Held dup.", amount: "\u20ac41,200", pct: 3 }
    ],
    rows: [
      {
        ref: "CN-2026-03",
        currency: "GBP",
        billed: "\u00a3165,000",
        received: "\u00a3165,000 (18 days)",
        status: "Matched",
        kind: "ok",
        detail: "Cleared in full against Lloyd's/corporate fee schedule.",
        chaser: ""
      },
      {
        ref: "CN-2026-06",
        currency: "USD",
        billed: "$320,000 (\u00a3256,000)",
        received: "$320,000 (24 days)",
        status: "Matched",
        kind: "ok",
        detail: "Booked at \u00a30.80/USD; bank credit reconciled cleanly.",
        chaser: ""
      },
      {
        ref: "CN-2026-07",
        currency: "USD",
        billed: "$310,000 (\u00a3248,000)",
        received: "$286,937.50 (\u00a3229,550)",
        status: "Underpaid (-\u00a318,450)",
        kind: "bad",
        detail:
          "Shortfall of $23,062.50 (\u00a318,450 eq.) caused by an unagreed " +
          "withholding deduction and intermediary bank fee.",
        chaser:
          "Subject: Remittance reconciliation query — Invoice CN-2026-07\n\n" +
          "Dear Alastair,\n\nThank you for the recent USD settlement on " +
          "invoice CN-2026-07 ($310,000 billed). Our bank credited " +
          "$286,937.50, leaving a balance of $23,062.50 (\u00a318,450 eq.). " +
          "Could your treasury team confirm whether a withholding deduction " +
          "or intermediary fee was applied so we can reconcile cleanly?\n\n" +
          "Kind regards,\nAccounts Desk (draft — human approval required)"
      },
      {
        ref: "CN-2026-09",
        currency: "EUR",
        billed: "\u20ac41,200 (\u00a335,020)",
        received: "\u20ac41,200 (27 days)",
        status: "Matched",
        kind: "ok",
        detail: "Original invoice matched and closed.",
        chaser: ""
      },
      {
        ref: "CN-2026-09B",
        currency: "EUR",
        billed: "\u20ac41,200 (\u00a335,020)",
        received: "Held (dup. submitted +4d)",
        status: "Duplicate Held",
        kind: "warn",
        detail:
          "Identical amount and matter reference raised 4 days after " +
          "CN-2026-09. Excluded from \u00a32,478,660 revenue total pending " +
          "credit note confirmation.",
        chaser:
          "Subject: Duplicate entry check — Ref CN-2026-09B (\u20ac41,200)\n\n" +
          "Dear Alastair,\n\nOur local ledger flagged CN-2026-09B " +
          "(\u20ac41,200) as a duplicate of already-settled invoice " +
          "CN-2026-09. We have placed CN-2026-09B on hold and prepared a " +
          "matching credit note—no payment is required.\n\n" +
          "Kind regards,\nAccounts Desk (draft — human approval required)"
      },
      {
        ref: "CN-2026-11",
        currency: "NOK",
        billed: "NOK 1,620,000 (\u00a3121,500)",
        received: "Unpaid (54 days)",
        status: "Overdue + \u00a35,670 FX drift",
        kind: "bad",
        detail:
          "54 days past invoice date. Spot NOK drifted from \u00a30.075 " +
          "booked rate to \u00a30.0715 (\u00a35,670 unrealised FX variance).",
        chaser:
          "Subject: Courteous reminder — NOK invoice CN-2026-11\n\n" +
          "Dear Maren,\n\nA brief reminder that invoice CN-2026-11 for " +
          "NOK 1,620,000 is now 54 days outstanding. If remittance is " +
          "scheduled from Oslo this week, please share the value date so " +
          "we can close the ledger cleanly.\n\n" +
          "Kind regards,\nAccounts Desk (draft — human approval required)"
      },
      {
        ref: "CN-2026-12",
        currency: "GBP",
        billed: "\u00a3137,500",
        received: "\u00a3137,500 (14 days)",
        status: "Matched",
        kind: "ok",
        detail: "Direct Sterling settlement inside 14-day terms.",
        chaser: ""
      }
    ],
    csvPreview:
      "ContactName,InvoiceNumber,Currency,Total,AccountCode,Status,Note\n" +
      "Caledonian North Sea,CN-2026-03,GBP,165000.00,200,PAID,Matched\n" +
      "Caledonian North Sea,CN-2026-07,USD,310000.00,200,PART_PAID,-18450 GBP gap\n" +
      "Caledonian North Sea,CN-2026-09B,EUR,41200.00,200,VOID_HOLD,Duplicate of 09\n" +
      "Caledonian North Sea,CN-2026-11,NOK,1620000.00,200,OVERDUE,54d + FX drift"
  };

  // --------------------------------------------------------------------------
  // Workflow 6: Thread Briefings & Missing-Details Chaser
  // --------------------------------------------------------------------------
  var THREADS_DATA = {
    matter: "14 Willow Mews, Hampstead NW3 0XX (\u00a31,850,000 · Ref WM-14)",
    messages: [
      {
        id: 1,
        when: "Mon 09:14",
        from: "Helen Brooks (Solicitor)",
        email: "helen.brooks@camden-conveyancing.example",
        body:
          "Attaching Memorandum of Sale for 14 Willow Mews (\u00a31,850,000). " +
          "Initial target exchange: Friday 16:00. Checklist of 8 required " +
          "items: Memo, signed engagement letter, ID, recent proof of funds " +
          "(<90 days), EPC, CP12, signed TA6, EICR, and formal lender " +
          "valuation letter.",
        tag: "Attachment: Memo_of_Sale.pdf"
      },
      {
        id: 2,
        when: "Mon 11:42",
        from: "Oliver Grant (Buyer's PA)",
        email: "pa@grant-family-office.example",
        body:
          "Signed engagement letter and passport ID copy attached. Proof of " +
          "funds statement coming shortly from the private bank.",
        tag: "2 attachments verified"
      },
      {
        id: 3,
        when: "Mon 15:08",
        from: "Oliver Grant (Buyer's PA)",
        email: "pa@grant-family-office.example",
        body:
          "Forwarding the bank statement I had on file (dated August 2026).",
        tag: "FLAG: >90 days old (fails AML recency)"
      },
      {
        id: 4,
        when: "Tue 08:55",
        from: "Priya Nair (Managing Agent)",
        email: "priya@heath-management.example",
        body:
          "Attached are the current EPC (Band C) and CP12 Gas Safety " +
          "Certificate. Confirming the vendor has also signed the TA6 " +
          "Property Information Form.",
        tag: "EPC + CP12 + TA6 verified"
      },
      {
        id: 5,
        when: "Tue 13:20",
        from: "Marcus Bell (Mortgage Broker)",
        email: "m.bell@mayfair-finance-demo.example",
        body:
          "Sent from my iPhone — valuer visited yesterday and verbally " +
          "sounded fine, formal lender valuation letter not issued yet.",
        tag: "MISSING: Formal valuation PDF"
      },
      {
        id: 6,
        when: "Wed 10:05",
        from: "Helen Brooks (Solicitor)",
        email: "helen.brooks@camden-conveyancing.example",
        body:
          "Update from seller's onward chain: exchange has moved strictly " +
          "forward to Thursday 16:00 (not Friday). Please confirm everyone " +
          "is aligned.",
        tag: "DEADLINE SHIFT: Thursday 16:00"
      },
      {
        id: 7,
        when: "Wed 14:40",
        from: "Simon Wade (Surveyor)",
        email: "s.wade@nw3-surveys.example",
        body:
          "Hi all, here is the signed EICR electrical certificate as " +
          "promised.",
        tag: "FLAG: Zero attachments on email"
      },
      {
        id: 8,
        when: "Wed 16:12",
        from: "Oliver Grant (Buyer's PA)",
        email: "pa@grant-family-office.example",
        body:
          "Are we all set for Friday? Let me know if anything else is " +
          "outstanding.",
        tag: "Outdated assumption (Friday)"
      }
    ],
    brief: [
      {
        text:
          "\u00a31,850,000 purchase of 14 Willow Mews (WM-14). Exchange " +
          "brought forward to Thursday 16:00 — buyer's PA still assumes " +
          "Friday.",
        refs: [1, 6, 8]
      },
      {
        text:
          "5 of 8 checklist items verified: Memo of Sale, signed engagement " +
          "letter, passport ID, EPC/CP12 certificates, and signed TA6.",
        refs: [1, 2, 4]
      },
      {
        text:
          "3 live blockers: stale August proof of funds (>90 days), omitted " +
          "EICR attachment on Simon's email, and pending lender valuation.",
        refs: [3, 5, 7]
      }
    ],
    checklist: [
      { item: "Memorandum of Sale", ok: true, owner: "Helen Brooks" },
      { item: "Signed Engagement Letter", ok: true, owner: "Oliver Grant" },
      { item: "Passport ID Copy", ok: true, owner: "Oliver Grant" },
      { item: "EPC (Band C) & CP12 Gas Safety", ok: true, owner: "Priya Nair" },
      { item: "Signed TA6 Property Info Form", ok: true, owner: "Priya Nair" },
      {
        item: "Fresh Proof of Funds (<90 days — Aug stmt rejected)",
        ok: false,
        owner: "Oliver Grant"
      },
      {
        item: "Signed EICR Certificate (attachment omitted)",
        ok: false,
        owner: "Simon Wade"
      },
      {
        item: "Formal Lender Valuation Letter",
        ok: false,
        owner: "Marcus Bell"
      }
    ],
    drafts: {
      warm:
        "Subject: 14 Willow Mews (WM-14) — Quick update & 3 remaining items\n\n" +
        "Dear all,\n\nThank you for sending through the Memorandum of Sale, " +
        "engagement letter, ID, EPC/CP12, and signed TA6—all safely on file.\n\n" +
        "Quick date check: exchange has moved forward to Thursday at 16:00 " +
        "(rather than Friday). To keep everything smooth, could we please " +
        "receive:\n" +
        "- Oliver: a recent bank statement dated within 90 days\n" +
        "- Simon: the signed EICR PDF (looks like it missed attaching)\n" +
        "- Marcus: the formal lender valuation letter once issued\n\n" +
        "Warm regards,\nPractice Desk (draft — human approval required)",
      firm:
        "Subject: ACTION REQUIRED — 14 Willow Mews exchange Thursday 16:00\n\n" +
        "All,\n\nFive checklist items are verified on WM-14. Please note the " +
        "revised exchange deadline is strictly Thursday 16:00 (not Friday). " +
        "Three mandatory items remain outstanding and block exchange:\n" +
        "1. Oliver Grant: Proof of funds (<90 days; August statement expired)\n" +
        "2. Simon Wade: Signed EICR PDF (missing from Wed 14:40 email)\n" +
        "3. Marcus Bell: Formal lender valuation letter\n\n" +
        "Please supply these by Thursday 11:00.\n\n" +
        "Kind regards,\nPractice Desk (draft — human approval required)"
    }
  };

  // --------------------------------------------------------------------------
  // Workflow 7: Voice Note -> Formal Letter, Tasks & Calendar
  // --------------------------------------------------------------------------
  var VOICE_DATA = {
    presets: [
      {
        id: "meridian",
        label: "Partner Meeting Memo (00:42)",
        segments: [
          {
            t: "00:08",
            text: "Right, quick note after seeing Eleanor Vance at Meridian " +
              "Holdings—18 Fitzjohns Yard break clause, don't let me forget, " +
              "we must serve written notice before 31st March 2027, six " +
              "months before September."
          },
          {
            t: "00:19",
            text: "Also she's happy with the revised \u00a348,000 annual " +
              "retainer cap provided we include two quarterly board attendances."
          },
          {
            t: "00:31",
            text: "Ask Thomas Reid to pull the signed 2022 counterpart lease " +
              "from the safe by Thursday 4pm."
          },
          {
            t: "00:42",
            text: "Let's book a 45-minute sign-off meeting with Eleanor and " +
              "Rory Gallagher next Wednesday at 10:30, in person at Fitzjohns " +
              "Yard, and send a confirming letter today."
          }
        ],
        letter:
          "Dear Eleanor,\n\nIt was a pleasure speaking with you today.\n\n" +
          "RE: Revised Retainer Terms & 18 Fitzjohns Yard Break Option\n\n" +
          "I write to confirm our agreed annual retainer cap of \u00a348,000 " +
          "(incorporating two quarterly board attendances), alongside the " +
          "upcoming 18 Fitzjohns Yard tenant break deadline on 31 March 2027 " +
          "(six months prior to 30 September 2027).\n\n" +
          "We look forward to seeing you and Rory next Wednesday at 10:30 at " +
          "Fitzjohns Yard to finalise both schedules.\n\n" +
          "Yours sincerely,\nSenior Partner (awaiting sign-off)",
        tasks: [
          {
            text: "Retrieve 2022 counterpart lease (18 Fitzjohns Yard) from safe",
            owner: "Thomas Reid",
            due: "Thu 16:00"
          },
          {
            text: "Issue updated ENG-204 letter (\u00a348,000 cap, 2 boards)",
            owner: "Senior Partner",
            due: "Today 17:30"
          },
          {
            text: "Set 30-day pre-warning ahead of 31 March 2027 break notice",
            owner: "Practice Diary",
            due: "26 Feb 2027"
          }
        ],
        invite: {
          title: "Meridian Holdings — Retainer & Break-Notice Sign-Off",
          when: "Wednesday, 10:30 - 11:15 GMT",
          where: "18 Fitzjohns Yard, London NW3 0ZZ (In person)",
          attendees:
            "eleanor.vance@meridian-holdings.example, " +
            "rory.gallagher@meridian-holdings.example"
        }
      },
      {
        id: "clinic",
        label: "Consultant Clinic Note (00:38)",
        segments: [
          {
            t: "00:09",
            text: "Post-clinic note for Mr Arthur Bramwell, seen today at " +
              "Northbridge Clinic regarding persistent right rotator cuff " +
              "pain over four months."
          },
          {
            t: "00:21",
            text: "Please dictate a letter to Dr Fiona MacLeod at Hampstead " +
              "Village Surgery explaining we are arranging a right shoulder " +
              "MRI arthrogram and checking private insurer pre-authorisation."
          },
          {
            t: "00:38",
            text: "Send the standard shoulder physiotherapy exercise sheet " +
              "today, and book a 30-minute follow-up clinic review in six " +
              "weeks' time."
          }
        ],
        letter:
          "Dear Dr MacLeod,\n\nRE: Mr Arthur Bramwell (fictional patient)\n\n" +
          "Thank you for referring Mr Bramwell, whom I reviewed today at " +
          "Northbridge Clinic with a four-month history of right rotator cuff " +
          "discomfort.\n\nWe are arranging a right shoulder MRI arthrogram " +
          "(subject to insurer pre-authorisation), have provided our " +
          "physiotherapy leaflet, and will review him again in six weeks.\n\n" +
          "Yours sincerely,\nDr Sanjay Patel (awaiting consultant sign-off)",
        tasks: [
          {
            text: "Book right shoulder MRI arthrogram slot",
            owner: "Clinic Secretary",
            due: "Tomorrow"
          },
          {
            text: "Confirm private insurer pre-authorisation code",
            owner: "Billing Desk",
            due: "Within 48 hrs"
          },
          {
            text: "Send standard physiotherapy exercise sheet to patient",
            owner: "Clinic Secretary",
            due: "Today"
          }
        ],
        invite: {
          title: "Follow-Up Review — Mr Arthur Bramwell (Northbridge Clinic)",
          when: "In 6 weeks, 14:00 - 14:30 GMT",
          where: "Northbridge Clinic, Consultation Room 2 (In person)",
          attendees: "s.patel@northbridge-clinic.example"
        }
      }
    ]
  };

  // --------------------------------------------------------------------------
  // Workflow 8: Instant Form Auto-Fill (Guided Form Assist)
  // --------------------------------------------------------------------------
  var FORMS_DATA = {
    sourceParts: [
      { text: "From: Harriet Pembridge <harriet@belsize-gallery-demo.example>\n", id: "signatory" },
      { text: "Subject: Renewal Proposal — Policy " },
      { text: "FA-2026-90", id: "policy" },
      { text: " / Lot " },
      { text: "BG-19", id: "policy" },
      { text: "\n\nHi team, please renew transit cover for " },
      { text: "Belsize Gallery Ltd", id: "entity" },
      { text: " with a " },
      { text: "\u00a3250,000", id: "limit" },
      { text: " single-conveyance limit for " },
      { text: "\"Winter Heath II\" (valued \u00a3185,000)", id: "valuation" },
      { text: " travelling to Geneva by NSI Gold courier.\n\n" },
      { text: "Schedule Note:\nCompany No.: " },
      { text: "00008412", id: "companyNo" },
      { text: "\nVAT Reg.: " },
      { text: "GB 000 4192 88", id: "vat" },
      { text: "\nAnnual Gallery Turnover: " },
      { text: "\u00a31,420,000", id: "turnover" },
      { text: "\n\nHarriet Pembridge · Director\n" },
      { text: "22 Belsize Courtyard, London NW3 0XX", id: "address" },
      { text: "\nDirect: " },
      { text: "020 7946 0528", id: "signatory" }
    ],
    fields: [
      { id: "entity", label: "Legal Entity Name", value: "Belsize Gallery Ltd", conf: "99% · Verified", src: "Email Body" },
      { id: "companyNo", label: "Companies House Number", value: "00008412", conf: "99% · Verified", src: "Schedule Note" },
      { id: "address", label: "Registered Address", value: "22 Belsize Courtyard, London NW3 0XX", conf: "98% · Extracted", src: "Signature" },
      { id: "vat", label: "VAT Registration", value: "GB 000 4192 88", conf: "99% · Extracted", src: "Schedule Note" },
      { id: "signatory", label: "Primary Signatory & Direct Dial", value: "Harriet Pembridge · 020 7946 0528", conf: "99% · Verified", src: "Header / Signature" },
      { id: "policy", label: "Policy / Matter Reference", value: "FA-2026-90 / Lot BG-19", conf: "98% · Extracted", src: "Subject Line" },
      { id: "limit", label: "Single-Conveyance Transit Limit", value: "\u00a3250,000", conf: "97% · Extracted", src: "Email Body" },
      { id: "valuation", label: "Declared Shipment Valuation", value: "\u00a3185,000 (\"Winter Heath II\")", conf: "99% · Extracted", src: "Email Body" },
      { id: "turnover", label: "Annual Gallery Turnover", value: "\u00a31,420,000", conf: "96% · Extracted", src: "Schedule Note" }
    ]
  };

  window.DEMO_SUITE_DATA = Object.freeze({
    workflows: WORKFLOWS,
    crm: CRM_DATA,
    archive: ARCHIVE_DATA,
    guardrails: GUARDRAILS_DATA,
    accounts: ACCOUNTS_DATA,
    threads: THREADS_DATA,
    voice: VOICE_DATA,
    forms: FORMS_DATA
  });
})();
