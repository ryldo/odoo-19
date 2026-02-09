"use client";

import { Plus, MoreHorizontal, LayoutGrid, List as ListIcon } from "lucide-react";

const stages = [
    {
        id: 1, name: "New", leads: [
            { id: 101, title: "Modern Desk Bundle", partner: "Azure Interior", revenue: "$5,000", priority: 2 },
            { id: 102, title: "Office Redesign", partner: "Brandon Freeman", revenue: "$12,400", priority: 1 }
        ]
    },
    {
        id: 2, name: "Qualified", leads: [
            { id: 103, title: "Cloud Services", partner: "Deco Addict", revenue: "$3,000", priority: 3 }
        ]
    },
    {
        id: 3, name: "Proposition", leads: [
            { id: 104, title: "Support Contract", partner: "Gemini", revenue: "$1,500", priority: 2 }
        ]
    },
    {
        id: 4, name: "Won", leads: [
            { id: 105, title: "Laptop Fleet", partner: "Ready Mat", revenue: "$45,000", priority: 3 }
        ]
    },
];

export default function CrmPage() {
    return (
        <div className="flex flex-col gap-6 h-full text-white">
            <header className="flex justify-between items-center">
                <div>
                    <h1 className="text-3xl font-bold">Pipeline</h1>
                    <p className="text-white/50">Track your opportunities and sales cycle.</p>
                </div>
                <div className="flex gap-3">
                    <div className="flex glass rounded-lg p-1">
                        <button className="p-1.5 bg-white/10 rounded-md"><LayoutGrid size={18} /></button>
                        <button className="p-1.5 hover:bg-white/5 rounded-md"><ListIcon size={18} /></button>
                    </div>
                    <button className="flex items-center gap-2 bg-odoo-teal px-4 py-2 rounded-lg font-medium shadow-lg shadow-teal-500/20">
                        <Plus size={20} />
                        New
                    </button>
                </div>
            </header>

            <div className="flex gap-4 overflow-x-auto pb-6 h-full scrollbar-hide">
                {stages.map((stage) => (
                    <div key={stage.id} className="flex-shrink-0 w-80 flex flex-col gap-4">
                        <div className="flex justify-between items-center px-2">
                            <div className="flex items-center gap-2">
                                <span className="font-bold uppercase text-xs tracking-widest text-white/60">{stage.name}</span>
                                <span className="bg-white/10 text-[10px] px-2 py-0.5 rounded-full font-bold">{stage.leads.length}</span>
                            </div>
                            <button className="text-white/20 hover:text-white"><Plus size={16} /></button>
                        </div>

                        <div className="flex flex-col gap-3">
                            {stage.leads.map((lead) => (
                                <div key={lead.id} className="glass-card !p-4 border-l-2 border-odoo-purple cursor-grab active:scale-95 transition-all">
                                    <div className="flex justify-between items-start mb-2">
                                        <h4 className="font-semibold text-sm truncate pr-4">{lead.title}</h4>
                                        <MoreHorizontal size={14} className="text-white/20 shrink-0" />
                                    </div>
                                    <div className="text-xs text-white/40 mb-3">{lead.partner}</div>
                                    <div className="flex justify-between items-end">
                                        <span className="text-sm font-bold text-odoo-teal">{lead.revenue}</span>
                                        <div className="flex gap-0.5">
                                            {[1, 2, 3].map(i => (
                                                <div key={i} className={`w-1.5 h-1.5 rounded-full ${i <= lead.priority ? 'bg-orange-400' : 'bg-white/10'}`} />
                                            ))}
                                        </div>
                                    </div>
                                </div>
                            ))}
                            <button className="w-full py-2 border-2 border-dashed border-white/5 rounded-xl text-xs text-white/20 hover:border-white/10 hover:text-white/40 transition-all">
                                + Add Opportunity
                            </button>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}
