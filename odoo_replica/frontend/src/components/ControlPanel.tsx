"use client";

import { usePathname } from "next/navigation";
import { Search, Filter, LayoutGrid, List as ListIcon, ChevronRight, Plus, Download, Printer } from "lucide-react";
import Link from "next/link";

interface ControlPanelProps {
    title: string;
    createLabel?: string;
    onCreate?: () => void;
    showSearch?: boolean;
}

export default function ControlPanel({ title, createLabel = "Create", onCreate, showSearch = true }: ControlPanelProps) {
    const pathname = usePathname();
    const paths = pathname.split("/").filter(x => x);

    return (
        <div className="flex flex-col gap-4 mb-8 sticky top-0 z-40 bg-[#0a0a0c]/80 backdrop-blur-md pt-2 pb-4 border-b border-white/5">
            {/* Breadcrumbs & Title */}
            <div className="flex justify-between items-center">
                <div className="flex items-center gap-2">
                    <Link href="/" className="text-white/40 hover:text-white transition-colors text-sm">Dashboard</Link>
                    {paths.map((path, idx) => (
                        <div key={path} className="flex items-center gap-2">
                            <ChevronRight size={14} className="text-white/20" />
                            <span className={`text-sm ${idx === paths.length - 1 ? 'text-white font-bold' : 'text-white/40 capitalize'}`}>
                                {path.charAt(0).toUpperCase() + path.slice(1)}
                            </span>
                        </div>
                    ))}
                </div>

                <div className="flex gap-2">
                    <button className="p-2 glass rounded-lg text-white/40 hover:text-white transition-all"><Download size={18} /></button>
                    <button className="p-2 glass rounded-lg text-white/40 hover:text-white transition-all"><Printer size={18} /></button>
                </div>
            </div>

            {/* Primary Actions & Search */}
            <div className="flex flex-col md:flex-row gap-4 items-start md:items-center justify-between">
                <div className="flex items-center gap-4">
                    <h1 className="text-3xl font-black text-white tracking-tight">{title}</h1>
                    <button
                        onClick={onCreate}
                        className="flex items-center gap-2 bg-odoo-teal hover:bg-teal-400 text-white px-5 py-2.5 rounded-xl font-bold transition-all shadow-lg shadow-teal-500/20 active:scale-95"
                    >
                        <Plus size={20} />
                        {createLabel}
                    </button>
                </div>

                {showSearch && (
                    <div className="flex w-full md:w-auto gap-2">
                        <div className="flex-1 md:w-80 relative">
                            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-white/20" size={18} />
                            <input
                                type="text"
                                placeholder="Search..."
                                className="w-full bg-white/5 border border-white/10 rounded-xl py-2.5 pl-10 pr-4 text-white focus:outline-none focus:border-odoo-teal/50 transition-all placeholder:text-white/10"
                            />
                        </div>
                        <button className="p-2.5 glass rounded-xl text-white/60 hover:text-white border border-white/5"><Filter size={20} /></button>
                        <div className="flex glass rounded-xl p-1 border border-white/5">
                            <button className="p-1.5 bg-white/10 rounded-md text-white"><ListIcon size={18} /></button>
                            <button className="p-1.5 hover:bg-white/5 rounded-md text-white/40"><LayoutGrid size={18} /></button>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}
