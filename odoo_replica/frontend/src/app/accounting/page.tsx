"use client";

import { CreditCard, Landmark, ReceiptText, FileSpreadsheet, TrendingUp, TrendingDown } from "lucide-react";

export default function AccountingPage() {
    const accounts = [
        { name: "Customer Invoices", balance: "$12,450.00", to_validate: 3, to_pay: 12 },
        { name: "Vendor Bills", balance: "-$5,230.12", to_validate: 1, to_pay: 5 },
        { name: "Bank (Main)", balance: "$45,200.00", to_reconcile: 24 },
        { name: "Cash", balance: "$1,200.00", to_reconcile: 0 },
    ];

    return (
        <div className="flex flex-col gap-8">
            <header className="flex justify-between items-center">
                <div>
                    <h1 className="text-3xl font-bold text-white">Full Accounting</h1>
                    <p className="text-white/50">Financial management, journals and reconciliations.</p>
                </div>
                <div className="flex gap-3">
                    <button className="glass px-4 py-2 rounded-lg text-sm text-white hover:bg-white/10 transition-colors flex items-center gap-2">
                        <FileSpreadsheet size={18} />
                        Reports
                    </button>
                    <button className="flex items-center gap-2 bg-odoo-purple text-white px-4 py-2 rounded-lg font-medium shadow-lg shadow-purple-500/20">
                        Create Invoice
                    </button>
                </div>
            </header>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {accounts.map((acc) => (
                    <div key={acc.name} className="glass-card flex flex-col gap-4 border-l-4 border-odoo-teal hover:border-white transition-all">
                        <div className="flex justify-between items-start">
                            <div className="flex items-center gap-3">
                                <div className="w-10 h-10 rounded-xl glass flex items-center justify-center text-odoo-teal">
                                    {acc.name.includes("Invoice") ? <ReceiptText size={20} /> : acc.name.includes("Bank") ? <Landmark size={20} /> : <CreditCard size={20} />}
                                </div>
                                <h3 className="text-xl font-bold text-white">{acc.name}</h3>
                            </div>
                            <div className="text-right">
                                <div className={`text-2xl font-black ${acc.balance.startsWith("-") ? 'text-red-400' : 'text-green-400'}`}>
                                    {acc.balance}
                                </div>
                                <span className="text-[10px] text-white/30 uppercase font-bold tracking-widest">Global Balance</span>
                            </div>
                        </div>

                        <div className="grid grid-cols-3 gap-4 border-t border-white/5 pt-4">
                            {acc.to_validate !== undefined && (
                                <div className="flex flex-col">
                                    <span className="text-white font-bold">{acc.to_validate}</span>
                                    <span className="text-[10px] text-white/40 uppercase">To Validate</span>
                                </div>
                            )}
                            {acc.to_pay !== undefined && (
                                <div className="flex flex-col">
                                    <span className="text-white font-bold">{acc.to_pay}</span>
                                    <span className="text-[10px] text-white/40 uppercase">Unpaid</span>
                                </div>
                            )}
                            {acc.to_reconcile !== undefined && (
                                <div className="flex flex-col">
                                    <span className="text-white font-bold">{acc.to_reconcile}</span>
                                    <span className="text-[10px] text-white/40 uppercase">To Reconcile</span>
                                </div>
                            )}
                        </div>

                        <div className="flex gap-2 mt-2">
                            <button className="flex-1 py-1.5 glass rounded-lg text-xs font-bold text-white/70 hover:text-white transition-colors">NEW</button>
                            <button className="flex-1 py-1.5 glass rounded-lg text-xs font-bold text-white/70 hover:text-white transition-colors uppercase">View All</button>
                        </div>
                    </div>
                ))}
            </div>

            <div className="glass-card">
                <div className="flex justify-between items-center mb-6">
                    <h2 className="text-xl font-semibold">Financial Performance</h2>
                    <div className="flex gap-4">
                        <div className="flex items-center gap-2">
                            <TrendingUp className="text-green-400" size={18} />
                            <span className="text-sm font-bold text-white">$45.2k Income</span>
                        </div>
                        <div className="flex items-center gap-2">
                            <TrendingDown className="text-red-400" size={18} />
                            <span className="text-sm font-bold text-white">$12.8k Expense</span>
                        </div>
                    </div>
                </div>

                <div className="h-48 w-full flex items-end gap-2 px-4 border-b border-white/10 pb-2">
                    {[40, 60, 45, 90, 65, 80, 55, 70, 85, 40, 30, 95].map((h, i) => (
                        <div key={i} className="flex-1 group relative flex flex-col items-center gap-2">
                            <div
                                className="w-full bg-gradient-to-t from-odoo-teal to-teal-400/50 rounded-t-sm transition-all hover:scale-x-110"
                                style={{ height: `${h}%` }}
                            />
                            <span className="text-[8px] text-white/20 uppercase font-bold">{["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][i]}</span>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
}
