"use client";

import ControlPanel from "@/components/ControlPanel";
import { Package, Truck, ArrowLeftRight, History, MoreVertical, AlertCircle, CheckCircle2 } from "lucide-react";

export default function InventoryPage() {
    const operations = [
        { name: "Receipts", count: 4, waiting: 2, color: "from-blue-500 to-blue-600", icon: Truck },
        { name: "Internal Transfers", count: 1, waiting: 0, color: "from-purple-500 to-purple-600", icon: ArrowLeftRight },
        { name: "Delivery Orders", count: 12, waiting: 5, color: "from-teal-500 to-teal-600", icon: Package },
        { name: "Returns", count: 1, waiting: 0, color: "from-red-500 to-red-600", icon: History },
    ];

    return (
        <div className="flex flex-col h-full animate-fade-in text-white">
            <ControlPanel title="Inventory Overview" createLabel="New Product" />

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-12">
                {operations.map((op) => (
                    <div key={op.name} className="glass-card flex flex-col gap-6 relative overflow-hidden group cursor-pointer border-l-4 border-white/5 hover:border-white/20">
                        <div className={`absolute -top-4 -right-4 w-32 h-32 bg-gradient-to-br ${op.color} opacity-[0.03] group-hover:opacity-10 rounded-full blur-3xl transition-all duration-700`} />

                        <div className="flex justify-between items-start z-10">
                            <div className={`p-3 rounded-2xl glass border-white/5 bg-gradient-to-br ${op.color} bg-opacity-10 text-white/80 group-hover:scale-110 transition-transform`}>
                                <op.icon size={24} />
                            </div>
                            <button className="text-white/10 hover:text-white transition-colors"><MoreVertical size={20} /></button>
                        </div>

                        <div className="flex flex-col z-10">
                            <h3 className="text-xl font-black tracking-tight mb-1">{op.name}</h3>
                            <div className="flex items-center gap-4">
                                <div className="flex flex-col">
                                    <span className="text-4xl font-black">{op.count}</span>
                                    <span className="text-[10px] text-white/30 uppercase font-black tracking-widest leading-none">To Process</span>
                                </div>
                                {op.waiting > 0 && (
                                    <div className="flex items-center gap-1.5 text-[10px] font-black uppercase bg-orange-500/10 text-orange-400 px-3 py-1.5 rounded-full border border-orange-500/20">
                                        <AlertCircle size={12} /> {op.waiting} Waiting
                                    </div>
                                )}
                            </div>
                        </div>

                        <button className="w-full py-3 bg-white/5 group-hover:bg-white/10 rounded-2xl text-xs font-black uppercase tracking-widest transition-all border border-white/5">
                            Open Transfers
                        </button>
                    </div>
                ))}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                <div className="lg:col-span-2 glass-card !p-0 overflow-hidden">
                    <div className="p-8 border-b border-white/5 flex justify-between items-center">
                        <h2 className="text-xl font-black uppercase tracking-widest text-white/40">Inventory Levels</h2>
                        <button className="text-xs font-bold text-odoo-teal hover:underline">View All Products</button>
                    </div>
                    <div className="p-4 space-y-2">
                        {[
                            { name: "Office Chair Black", stock: 45, val: "$4,500", status: "In Stock" },
                            { name: "Corner Desk Right", stock: 12, val: "$3,200", status: "Low Stock" },
                            { name: "Storage Box L", stock: 156, val: "$1,560", status: "In Stock" },
                            { name: "Laptop Pro 15\"", stock: 3, val: "$4,500", status: "Critical" },
                        ].map(item => (
                            <div key={item.name} className="flex items-center justify-between p-4 rounded-2xl hover:bg-white/[0.03] transition-all group">
                                <div className="flex items-center gap-4">
                                    <div className="w-12 h-12 rounded-xl glass flex items-center justify-center text-white/20 group-hover:text-odoo-teal transition-colors"><Package size={24} /></div>
                                    <div>
                                        <span className="text-lg font-bold text-white/90 block">{item.name}</span>
                                        <span className={`text-[10px] font-black uppercase tracking-widest ${item.status === 'Critical' ? 'text-red-400' : item.status === 'Low Stock' ? 'text-orange-400' : 'text-teal-400'}`}>
                                            {item.status}
                                        </span>
                                    </div>
                                </div>
                                <div className="text-right">
                                    <div className="text-xl font-black text-white">{item.stock} <span className="text-sm font-normal text-white/30 font-sans">Units</span></div>
                                    <div className="text-xs text-white/20 font-mono font-bold">{item.val} Estimated Value</div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>

                <div className="glass-card flex flex-col gap-8">
                    <div className="flex justify-between items-center">
                        <h2 className="text-xl font-black uppercase tracking-widest text-white/40">Latest Activity</h2>
                        <History size={18} className="text-white/20" />
                    </div>
                    <div className="space-y-6 flex-1 overflow-auto pr-2 scrollbar-hide">
                        {[
                            { ref: "WH/IN/0012", type: "Receipt", date: "2h ago", status: "Done" },
                            { ref: "WH/OUT/0543", type: "Delivery", date: "4h ago", status: "Waiting" },
                            { ref: "WH/INT/0098", type: "Internal", date: "Yesterday", status: "Done" },
                        ].map((move, idx) => (
                            <div key={idx} className="flex items-start gap-4 group">
                                <div className="relative">
                                    <div className={`w-10 h-10 rounded-xl glass flex items-center justify-center ${move.status === 'Done' ? 'text-teal-400' : 'text-orange-400'}`}>
                                        {move.status === 'Done' ? <CheckCircle2 size={18} /> : <AlertCircle size={18} />}
                                    </div>
                                    {idx < 2 && <div className="absolute top-10 left-5 w-[1px] h-12 bg-white/5" />}
                                </div>
                                <div className="flex-1 min-w-0">
                                    <div className="text-sm font-bold text-white group-hover:text-odoo-teal transition-colors cursor-pointer">{move.ref}</div>
                                    <div className="text-[10px] text-white/30 uppercase tracking-widest font-black leading-tight mt-1">{move.type} • {move.date}</div>
                                </div>
                            </div>
                        ))}
                    </div>
                    <button className="w-full py-3 glass rounded-2xl text-[10px] font-black uppercase tracking-widest hover:bg-white/10 transition-all border-white/5 shadow-xl">
                        View Full Audit Log
                    </button>
                </div>
            </div>
        </div>
    );
}
