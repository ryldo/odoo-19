"use client";

import ControlPanel from "@/components/ControlPanel";
import { ArrowUpRight } from "lucide-react";
import Link from "next/link";

const orders = [
    { id: 1, name: "SO001", partner: "Azure Interior", date: "2024-05-20", total: "$1,200.00", state: "sale" },
    { id: 2, name: "SO002", partner: "Deco Addict", date: "2024-05-21", total: "$850.50", state: "draft" },
    { id: 3, name: "SO003", partner: "Gemini Furniture", date: "2024-05-21", total: "$2,100.00", state: "sent" },
    { id: 4, name: "SO004", partner: "Ready Mat", date: "2024-05-22", total: "$430.00", state: "sale" },
];

const stateColors: Record<string, string> = {
    draft: "bg-gray-500/10 text-gray-400 border-gray-500/20",
    sent: "bg-blue-500/10 text-blue-400 border-blue-500/20",
    sale: "bg-teal-500/10 text-teal-400 border-teal-500/20",
    cancel: "bg-red-500/10 text-red-400 border-red-500/20",
};

export default function SalesPage() {
    return (
        <div className="flex flex-col h-full">
            <ControlPanel title="Sales Orders" createLabel="New Order" />

            <div className="flex-1 glass overflow-hidden rounded-3xl border border-white/5 shadow-2xl">
                <table className="w-full text-left border-collapse">
                    <thead>
                        <tr className="text-[10px] uppercase tracking-[0.2em] text-white/30 bg-white/[0.02]">
                            <th className="px-8 py-5 font-bold">Number</th>
                            <th className="px-8 py-5 font-bold">Customer</th>
                            <th className="px-8 py-5 font-bold">Date</th>
                            <th className="px-8 py-5 font-bold">Untaxed</th>
                            <th className="px-8 py-5 font-bold text-center">Status</th>
                            <th className="px-8 py-5 font-bold text-right">View</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-white/5">
                        {orders.map((order) => (
                            <tr key={order.id} className="hover:bg-white/[0.03] transition-all group">
                                <td className="px-8 py-6">
                                    <span className="font-black text-odoo-teal tracking-tight">{order.name}</span>
                                </td>
                                <td className="px-8 py-6">
                                    <div className="font-bold text-white/90">{order.partner}</div>
                                    <div className="text-[10px] text-white/20 uppercase tracking-wider">Commercial Partner</div>
                                </td>
                                <td className="px-8 py-6 text-white/50 text-sm font-medium">{order.date}</td>
                                <td className="px-8 py-6 text-white font-mono font-bold">{order.total}</td>
                                <td className="px-8 py-6">
                                    <div className="flex justify-center">
                                        <span className={`px-4 py-1 rounded-full text-[10px] font-black uppercase border ${stateColors[order.state]}`}>
                                            {order.state === 'sale' ? 'Confirmed' : order.state}
                                        </span>
                                    </div>
                                </td>
                                <td className="px-8 py-6 text-right">
                                    <Link href={`/sales/${order.id}`} className="inline-flex p-3 glass rounded-2xl text-white/20 group-hover:text-odoo-teal group-hover:scale-110 transition-all border border-white/5">
                                        <ArrowUpRight size={20} />
                                    </Link>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
