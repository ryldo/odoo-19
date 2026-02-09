"use client";

import ControlPanel from "@/components/ControlPanel";
import { ChevronLeft, Mail, Printer, MoreVertical, Send, CheckCircle2 } from "lucide-react";
import Link from "next/link";

export default function SaleOrderForm({ params }: { params: { id: string } }) {
    return (
        <div className="flex flex-col h-full text-white">
            <ControlPanel title={`SO00${params.id}`} createLabel="Edit" />

            {/* Form Status Bar */}
            <div className="glass rounded-2xl p-2 mb-6 flex justify-between items-center border border-white/10">
                <div className="flex gap-2">
                    <button className="bg-odoo-teal px-4 py-2 rounded-xl text-sm font-bold shadow-lg shadow-teal-500/20">Confirm</button>
                    <button className="glass px-4 py-2 rounded-xl text-sm font-bold hover:bg-white/10">Send by Email</button>
                    <button className="glass px-4 py-2 rounded-xl text-sm font-bold hover:bg-white/10">Cancel</button>
                </div>

                <div className="flex items-center gap-1 pr-4">
                    {['Quotation', 'Sent', 'Sales Order'].map((step, i) => (
                        <div key={step} className="flex items-center gap-1">
                            <span className={`text-[10px] font-black uppercase tracking-widest ${i === 0 ? 'text-odoo-teal' : 'text-white/20'}`}>{step}</span>
                            {i < 2 && <div className="w-4 h-[1px] bg-white/10" />}
                        </div>
                    ))}
                </div>
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-4 gap-8">
                {/* Main Sheet */}
                <div className="xl:col-span-3 space-y-8">
                    <div className="glass rounded-[32px] p-10 border border-white/5 shadow-2xl relative overflow-hidden">
                        <div className="absolute top-0 right-0 w-64 h-64 bg-odoo-teal/5 blur-[100px] pointer-events-none" />

                        <header className="mb-12">
                            <div className="text-odoo-teal font-black text-sm uppercase tracking-widest mb-2">Draft Quotation</div>
                            <h2 className="text-5xl font-black tracking-tight mb-8">SO00{params.id}</h2>

                            <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
                                <div className="space-y-6">
                                    <div className="group">
                                        <label className="text-[10px] font-black text-white/30 uppercase tracking-[0.2em] mb-1 block">Customer</label>
                                        <div className="text-xl font-bold border-b border-white/5 pb-2 group-hover:border-odoo-teal transition-all">Azure Interior</div>
                                    </div>
                                    <div className="group">
                                        <label className="text-[10px] font-black text-white/30 uppercase tracking-[0.2em] mb-1 block">Expiration</label>
                                        <div className="text-xl font-medium border-b border-white/5 pb-2">2024-06-20</div>
                                    </div>
                                </div>
                                <div className="space-y-6">
                                    <div className="group">
                                        <label className="text-[10px] font-black text-white/30 uppercase tracking-[0.2em] mb-1 block">Pricelist</label>
                                        <div className="text-xl font-medium border-b border-white/5 pb-2">Public Pricelist (USD)</div>
                                    </div>
                                    <div className="group">
                                        <label className="text-[10px] font-black text-white/30 uppercase tracking-[0.2em] mb-1 block">Payment Terms</label>
                                        <div className="text-xl font-medium border-b border-white/5 pb-2">Immediate Payment</div>
                                    </div>
                                </div>
                            </div>
                        </header>

                        {/* Order Lines */}
                        <div className="space-y-6">
                            <div className="flex border-b border-white/10 pb-2">
                                <button className="text-sm font-bold text-odoo-teal border-b-2 border-odoo-teal pb-2 px-4 transition-all">Order Lines</button>
                                <button className="text-sm font-bold text-white/30 hover:text-white/60 pb-2 px-4 transition-all">Optional Products</button>
                                <button className="text-sm font-bold text-white/30 hover:text-white/60 pb-2 px-4 transition-all">Other Info</button>
                            </div>

                            <table className="w-full text-left">
                                <thead>
                                    <tr className="text-[10px] font-black uppercase text-white/20">
                                        <th className="py-4">Product</th>
                                        <th className="py-4">Description</th>
                                        <th className="py-4 text-right">Qty</th>
                                        <th className="py-4 text-right">Unit Price</th>
                                        <th className="py-4 text-right">Subtotal</th>
                                    </tr>
                                </thead>
                                <tbody className="divide-y divide-white/5">
                                    <tr className="group">
                                        <td className="py-4 font-bold">Office Chair Black</td>
                                        <td className="py-4 text-white/40 text-sm">Comfortable executive office chair</td>
                                        <td className="py-4 text-right font-mono">2.00</td>
                                        <td className="py-4 text-right font-mono">$150.00</td>
                                        <td className="py-4 text-right font-black text-odoo-teal">$300.00</td>
                                    </tr>
                                    <tr className="group">
                                        <td className="py-4 font-bold">Corner Desk Right Sit</td>
                                        <td className="py-4 text-white/40 text-sm">Large corner desk for multi-monitor setup</td>
                                        <td className="py-4 text-right font-mono">1.00</td>
                                        <td className="py-4 text-right font-mono">$850.00</td>
                                        <td className="py-4 text-right font-black text-odoo-teal">$850.00</td>
                                    </tr>
                                </tbody>
                            </table>

                            <div className="flex justify-end pt-8">
                                <div className="w-80 space-y-3">
                                    <div className="flex justify-between text-sm">
                                        <span className="text-white/40 uppercase font-black tracking-widest">Untaxed Amount</span>
                                        <span className="font-bold">$1,150.00</span>
                                    </div>
                                    <div className="flex justify-between text-sm">
                                        <span className="text-white/40 uppercase font-black tracking-widest">Taxes</span>
                                        <span className="font-bold">$172.50</span>
                                    </div>
                                    <div className="flex justify-between text-2xl font-black border-t border-white/10 pt-4">
                                        <span className="text-white">Total</span>
                                        <span className="text-odoo-teal">$1,322.50</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Chatter Sidebar */}
                <div className="space-y-6">
                    <div className="glass rounded-[32px] p-6 border border-white/5 flex flex-col h-full min-h-[600px]">
                        <div className="flex justify-between items-center mb-6">
                            <h3 className="font-black uppercase text-xs tracking-widest text-white/40">History & Chat</h3>
                            <button className="p-2 hover:bg-white/10 rounded-lg transition-colors"><MoreVertical size={16} /></button>
                        </div>

                        <div className="flex-1 space-y-6 overflow-auto pr-2 scrollbar-hide">
                            <div className="flex gap-3">
                                <div className="w-8 h-8 rounded-full bg-odoo-purple flex items-center justify-center text-[10px] font-bold">JD</div>
                                <div className="flex-1 space-y-1">
                                    <div className="flex justify-between items-center">
                                        <span className="text-xs font-bold">John Doe</span>
                                        <span className="text-[10px] text-white/20">2h ago</span>
                                    </div>
                                    <p className="text-xs text-white/60 glass p-3 rounded-2xl rounded-tl-none border-white/5">
                                        The client requested a discount on the desk. Should we approve?
                                    </p>
                                </div>
                            </div>

                            <div className="flex items-center gap-2 text-[10px] font-black text-white/20 uppercase tracking-widest before:flex-1 before:h-[1px] before:bg-white/5 after:flex-1 after:h-[1px] after:bg-white/5">
                                May 23, 2024
                            </div>

                            <div className="flex gap-3">
                                <div className="w-8 h-8 rounded-full bg-teal-500/20 border border-teal-500/40 flex items-center justify-center text-teal-400">
                                    <CheckCircle2 size={14} />
                                </div>
                                <div className="flex-1 space-y-1 py-1">
                                    <span className="text-xs font-bold">System</span>
                                    <p className="text-xs text-white/40 italic">Quotation SO00{params.id} created.</p>
                                </div>
                            </div>
                        </div>

                        <div className="mt-6 pt-6 border-t border-white/10">
                            <div className="relative">
                                <textarea
                                    placeholder="Send a message..."
                                    className="w-full bg-white/5 border border-white/10 rounded-2xl p-4 text-xs focus:outline-none focus:border-odoo-pink transition-all resize-none h-24"
                                />
                                <button className="absolute bottom-3 right-3 p-2 bg-odoo-teal rounded-xl hover:scale-110 active:scale-95 transition-all">
                                    <Send size={14} />
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
