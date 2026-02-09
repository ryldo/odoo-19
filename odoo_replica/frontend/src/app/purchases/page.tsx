"use client";

import ControlPanel from "@/components/ControlPanel";
import { Plus, Search, Filter, Truck, ShoppingBag, Calendar, User, FileText, BadgePercent } from "lucide-react";

const purchases = [
    { id: 1, name: "PO001", partner: "Corner Desk Supplies", date: "2024-05-18", total: "$4,500.00", state: "purchase", doc: "01-Factura", docNum: "F001-00004521", tax: "18% IGV" },
    { id: 2, name: "PO002", partner: "Lumber Inc", date: "2024-05-19", total: "$1,250.00", state: "to_receive", doc: "01-Factura", docNum: "F008-00001200", tax: "18% IGV" },
    { id: 3, name: "PO003", partner: "Office Tech", date: "2024-05-20", total: "$8,900.00", state: "draft", doc: "03-Boleta", docNum: "B001-00000543", tax: "0% Exo" },
];

const stateColors: Record<string, string> = {
    draft: "bg-gray-500/10 text-gray-400 border-gray-500/20",
    to_receive: "bg-orange-500/10 text-orange-400 border-orange-500/20",
    purchase: "bg-teal-500/10 text-teal-400 border-teal-500/20",
};

export default function PurchasesPage() {
    return (
        <div className="flex flex-col h-full animate-fade-in text-white">
            <ControlPanel title="Purchase Orders" createLabel="New Order" />

            <div className="flex-1 glass overflow-hidden rounded-[32px] border border-white/5 shadow-2xl">
                <table className="w-full text-left">
                    <thead>
                        <tr className="text-[10px] uppercase tracking-[0.2em] text-white/30 bg-white/[0.02]">
                            <th className="px-8 py-5 font-bold">Reference</th>
                            <th className="px-8 py-5 font-bold">Peru Local.</th>
                            <th className="px-8 py-5 font-bold">Vendor</th>
                            <th className="px-8 py-5 font-bold">Tax</th>
                            <th className="px-8 py-5 font-bold">Total</th>
                            <th className="px-8 py-5 font-bold text-center">Status</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-white/5">
                        {purchases.map((po) => (
                            <tr key={po.id} className="hover:bg-white/[0.03] transition-all group cursor-pointer">
                                <td className="px-8 py-6">
                                    <div className="flex items-center gap-3">
                                        <div className="w-10 h-10 rounded-xl glass flex items-center justify-center text-orange-400/50 group-hover:text-orange-400 transition-colors">
                                            <ShoppingBag size={18} />
                                        </div>
                                        <div className="flex flex-col">
                                            <span className="font-black text-white tracking-tight leading-tight">{po.name}</span>
                                            <span className="text-[10px] text-white/20 font-medium">{po.date}</span>
                                        </div>
                                    </div>
                                </td>
                                <td className="px-8 py-6">
                                    <div className="flex flex-col gap-1">
                                        <div className="flex items-center gap-2 text-xs font-bold text-odoo-teal">
                                            <FileText size={12} /> {po.doc}
                                        </div>
                                        <div className="text-[10px] font-mono text-white/40">{po.docNum}</div>
                                    </div>
                                </td>
                                <td className="px-8 py-6">
                                    <div className="font-bold text-white/90">{po.partner}</div>
                                    <div className="text-[10px] text-white/20 uppercase tracking-widest flex items-center gap-1">
                                        <User size={10} /> Verified Supplier
                                    </div>
                                </td>
                                <td className="px-8 py-6">
                                    <div className="flex items-center gap-1.5 text-xs text-white/60">
                                        <BadgePercent size={14} className="text-odoo-purple" />
                                        {po.tax}
                                    </div>
                                </td>
                                <td className="px-8 py-6 text-white font-mono font-bold">{po.total}</td>
                                <td className="px-8 py-6">
                                    <div className="flex justify-center">
                                        <span className={`px-4 py-1 rounded-full text-[10px] font-black uppercase border ${stateColors[po.state]}`}>
                                            {po.state.replace("_", " ")}
                                        </span>
                                    </div>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>

                {/* Empty State Mockup */}
                {purchases.length === 0 && (
                    <div className="flex flex-col items-center justify-center py-32 text-white/20 gap-4">
                        <ShoppingBag size={64} strokeWidth={1} />
                        <div className="text-center">
                            <h3 className="text-xl font-bold text-white/40">No Purchase Orders Found</h3>
                            <p className="text-sm">Start by creating your first supply request.</p>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}
