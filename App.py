import React from "react"; import { motion } from "framer-motion"; import { ClipboardList, Building2, Target, Users, BarChart3, ShieldCheck, DollarSign, GitBranch, Gauge, FileText, Presentation, Database, Search, CheckCircle2, AlertTriangle, CalendarDays, Layers, Workflow, Package, Factory, Handshake, Rocket, Download, Compass, } from "lucide-react";

const cardBase = "rounded-2xl border border-cyan-300/30 bg-slate-900/80 shadow-lg shadow-cyan-950/40 backdrop-blur p-4";

const SectionTitle = ({ children }) => (

  <div className="flex items-center justify-center gap-3 py-2">
    <div className="h-px flex-1 bg-gradient-to-r from-transparent via-amber-400/70 to-cyan-300/50" />
    <h2 className="tracking-[0.35em] text-amber-300 font-bold text-sm md:text-lg uppercase">
      {children}
    </h2>
    <div className="h-px flex-1 bg-gradient-to-l from-transparent via-amber-400/70 to-cyan-300/50" />
  </div>
);const MiniCard = ({ icon: Icon, title, text, number }) => ( <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.35 }} className={${cardBase} relative min-h-[150px] flex flex-col items-center text-center justify-start}

> 

{number && (
  <div className="absolute -top-3 -left-3 h-8 w-8 rounded-full bg-amber-300 text-slate-950 font-black flex items-center justify-center border border-amber-100">
    {number}
  </div>
)}
<Icon className="h-10 w-10 text-amber-200 mb-3" />
<h3 className="font-bold text-cyan-100 text-sm md:text-base leading-tight">{title}</h3>
<p className="text-slate-300 text-xs md:text-sm mt-2 leading-snug">{text}</p>

</motion.div> );

const Pill = ({ icon: Icon, label }) => (

  <div className="rounded-xl border border-cyan-300/30 bg-cyan-950/50 px-3 py-3 flex flex-col items-center gap-2 min-w-[88px]">
    <Icon className="h-6 w-6 text-amber-200" />
    <span className="text-xs font-semibold text-cyan-100 text-center">{label}</span>
  </div>
);const Arrow = () => <div className="hidden md:block text-amber-300 text-3xl font-black">→</div>;

export default function DSGEBusinessCaseSystemMap() { const inputs = [ [Building2, "Organization", "Customer, partner, employer, funder, or internal DSGE opportunity"], [AlertTriangle, "Problem", "Pain point, delay, waste, rework, cost, risk, or missed opportunity"], [DollarSign, "Cost / Value", "Current burden, avoided cost, revenue protected, or funding path"], [Users, "Stakeholders", "Sponsor, owner, team, customer, vendors, partners, decision makers"], [Target, "Desired Condition", "What good looks like when the problem is solved"], [CalendarDays, "Timeframe", "30, 60, or 90-day pilot window with decision gate"], [BarChart3, "KPIs", "Cycle time, rework, cost, quality, readiness, risk, cash collected"], [ShieldCheck, "Constraints", "No disruption, no unfunded work, no unclear scope, no spend before proof"], ];

const process = [ [ClipboardList, "Problem Frame", "Define who has the problem, what it costs, and why it matters now"], [Workflow, "Solution Logic", "Connect PM governance, Scrum cadence, or DSGE zero-cash execution to the pain"], [GitBranch, "Pilot Design", "Limit scope to one site, workflow, customer, process, or material stream"], [Users, "Role Mapping", "Assign sponsor, project manager, owner, facilitator, team, and stakeholders"], [Layers, "Backlog Build", "Translate pain into visible work items, owners, blockers, and due dates"], [Gauge, "KPI Scorecard", "Pick 3 to 7 measures and establish baseline, target, current, trend, and owner"], [ShieldCheck, "Risk Gate", "Check go/no-go criteria before spending money or scaling"], [Rocket, "Decision Request", "Ask for paid pilot, approval, MOU, sponsor, purchase order, or next gate"], ];

const outputs = [ [FileText, "One-Page Business Case", "Plain-language problem, solution, value, risks, and decision request"], [Presentation, "Pitch / Slide Outline", "Executive-ready story for leadership, customer, partner, or interview"], [BarChart3, "KPI Scorecard", "Simple tracking for speed, quality, money, labor, operations, risk, and partners"], [ClipboardList, "Project Charter", "Scope, owner, sponsor, timeline, assumptions, constraints, and success criteria"], [Workflow, "Sprint / Work Plan", "Short-cycle execution rhythm with blockers, reviews, and lessons learned"], [Handshake, "Partner Packet", "Roles, RACI, outreach script, MOU logic, and commitment tracker"], [DollarSign, "Financial Value Case", "Avoided cost + labor saved + waste reduced + revenue protected - pilot cost"], [ShieldCheck, "Go / No-Go Gate", "Scale, modify, pause, or stop based on evidence"], [Package, "Packaging Use Case", "PCA-style design-to-production, waste reduction, readiness, and customer response"], [Factory, "Operations Use Case", "Maintenance, logistics, plant readiness, process improvement, and workflow control"], [Search, "Grant-Readiness Use Case", "Scope, workplan, budget, metrics, partners, and support documents"], [Download, "Exportable Deliverable", "PDF, slide, spreadsheet, dashboard, or executive packet"], ];

const tools = [ [Building2, "Org"], [AlertTriangle, "Problem"], [DollarSign, "Cost"], [Target, "Goal"], [Users, "Owner"], [Gauge, "KPI"], [ShieldCheck, "Risk"], [Workflow, "Backlog"], [CalendarDays, "30/60/90"], [Handshake, "Partner"], [CheckCircle2, "Decision"], ];

return ( <div className="min-h-screen bg-slate-950 text-slate-100 p-4 md:p-8 font-sans overflow-hidden"> <div className="max-w-7xl mx-auto relative"> <div className="absolute inset-0 opacity-20 bg-[radial-gradient(circle_at_top_left,#22d3ee,transparent_30%),radial-gradient(circle_at_bottom_right,#f59e0b,transparent_25%)]" /> <div className="relative border border-cyan-300/30 rounded-[2rem] p-4 md:p-8 bg-slate-950/90 shadow-2xl shadow-cyan-950/50"> <header className="text-center mb-6"> <div className="flex items-center justify-center gap-4 mb-3"> <Compass className="h-12 w-12 text-amber-300" /> <h1 className="text-3xl md:text-6xl font-black tracking-tight text-amber-100"> Repeatable Business Case System </h1> </div> <p className="text-cyan-200 font-semibold tracking-widest uppercase text-xs md:text-sm"> Inputs → Processing → Outputs → Drill-Down Tools → Upgrade Path </p> </header>

<SectionTitle>Inputs</SectionTitle>
      <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-8 gap-3 mb-6">
        {inputs.map(([Icon, title, text]) => (
          <MiniCard key={title} icon={Icon} title={title} text={text} />
        ))}
      </div>

      <SectionTitle>Processing Layer</SectionTitle>
      <div className="grid grid-cols-1 md:grid-cols-8 gap-3 mb-6 items-stretch">
        {process.map(([Icon, title, text], index) => (
          <div key={title} className="flex items-center gap-3">
            <MiniCard icon={Icon} title={title} text={text} number={index + 1} />
            {index < process.length - 1 && <Arrow />}
          </div>
        ))}
      </div>

      <SectionTitle>Outputs</SectionTitle>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
        {outputs.map(([Icon, title, text], index) => (
          <MiniCard key={title} icon={Icon} title={title} text={text} number={index + 1} />
        ))}
      </div>

      <SectionTitle>Drill-Down Tools</SectionTitle>
      <div className="flex flex-wrap justify-center gap-3 mb-6">
        {tools.map(([Icon, label]) => (
          <Pill key={label} icon={Icon} label={label} />
        ))}
      </div>

      <SectionTitle>Upgrade Path</SectionTitle>
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 items-stretch mb-6">
        <div className={`${cardBase} flex items-center gap-4`}>
          <FileText className="h-12 w-12 text-cyan-200" />
          <div>
            <div className="text-amber-200 font-black">1. Quick Card</div>
            <div className="text-sm text-slate-300">One-page artifact for fast calls and meetings</div>
          </div>
        </div>
        <div className={`${cardBase} flex items-center gap-4`}>
          <Database className="h-12 w-12 text-cyan-200" />
          <div>
            <div className="text-amber-200 font-black">2. Reusable Template</div>
            <div className="text-sm text-slate-300">Fill-in business case, charter, KPIs, risk gate</div>
          </div>
        </div>
        <div className={`${cardBase} flex items-center gap-4`}>
          <BarChart3 className="h-12 w-12 text-cyan-200" />
          <div>
            <div className="text-amber-200 font-black">3. Dashboard</div>
            <div className="text-sm text-slate-300">Track pilots, value, blockers, partners, decisions</div>
          </div>
        </div>
        <div className={`${cardBase} flex items-center gap-4`}>
          <Rocket className="h-12 w-12 text-cyan-200" />
          <div>
            <div className="text-amber-200 font-black">4. Operating System</div>
            <div className="text-sm text-slate-300">Repeatable DSGE/PCA-style proposal and execution engine</div>
          </div>
        </div>
      </div>

      <footer className="border-t border-cyan-300/30 pt-5 text-center">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-3 text-xs md:text-sm tracking-widest uppercase font-bold text-cyan-200">
          <div>Evidence First</div>
          <div>Business Value Always</div>
          <div>No Spend Before Proof</div>
          <div>Scale Only With Data</div>
        </div>
        <div className="mt-5 rounded-2xl bg-amber-300/10 border border-amber-300/30 p-4 text-amber-100 font-semibold">
          Artifact Standard: Problem → Impact → Solution → Pilot → KPIs → Risks → Value → Decision → Next Step
        </div>
      </footer>
    </div>
  </div>
</div>

); }
