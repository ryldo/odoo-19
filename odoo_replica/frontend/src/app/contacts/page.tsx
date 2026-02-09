"use client";

import ControlPanel from "@/components/ControlPanel";
import { MoreVertical, Mail, Phone, MapPin, Globe, Building2, Plus } from "lucide-react";

const contacts = [
    { id: 1, name: "Azure Interior", email: "azure@example.com", phone: "+1 555-0199", city: "San Francisco", is_company: true, tags: ["Customer", "Premium"] },
    { id: 2, name: "Brandon Freeman", email: "brandon@azure.com", phone: "+1 555-0100", city: "San Francisco", is_company: false, tags: ["Contact"] },
    { id: 3, name: "Deco Addict", email: "deco@example.com", phone: "+1 555-0188", city: "New York", is_company: true, tags: ["Vendor"] },
];

export default function ContactsPage() {
    return (
        <div className="flex flex-col h-full text-white">
            <ControlPanel title="Contacts" createLabel="Create" />

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {contacts.map((contact) => (
                    <div key={contact.id} className="glass-card flex flex-col gap-6 group relative overflow-hidden">
                        <div className="absolute top-0 right-0 w-32 h-32 bg-odoo-teal/5 blur-3xl pointer-events-none" />

                        <div className="flex gap-4 items-start">
                            <div className="w-16 h-16 rounded-2xl bg-gradient-to-br from-odoo-purple/50 to-teal-500/50 flex items-center justify-center text-2xl font-black border border-white/10 shrink-0 shadow-xl group-hover:scale-110 transition-transform">
                                {contact.name.charAt(0)}
                            </div>
                            <div className="flex-1 min-w-0">
                                <div className="flex justify-between items-start">
                                    <h3 className="text-xl font-bold truncate pr-6 hover:text-odoo-teal transition-colors cursor-pointer">{contact.name}</h3>
                                    <button className="text-white/20 hover:text-white transition-colors"><MoreVertical size={20} /></button>
                                </div>
                                <div className="flex items-center gap-1.5 mt-1">
                                    {contact.is_company ? <Building2 size={12} className="text-white/40" /> : <Globe size={12} className="text-white/40" />}
                                    <span className="text-[10px] font-black uppercase text-white/40 tracking-widest">
                                        {contact.is_company ? 'Company' : 'Individual'}
                                    </span>
                                </div>
                            </div>
                        </div>

                        <div className="space-y-3">
                            <div className="flex items-center gap-3 text-sm text-white/50 group-hover:text-white/80 transition-colors">
                                <div className="w-8 h-8 rounded-lg glass flex items-center justify-center border-white/5"><Mail size={14} /></div>
                                <span className="truncate">{contact.email}</span>
                            </div>
                            <div className="flex items-center gap-3 text-sm text-white/50 group-hover:text-white/80 transition-colors">
                                <div className="w-8 h-8 rounded-lg glass flex items-center justify-center border-white/5"><Phone size={14} /></div>
                                <span>{contact.phone}</span>
                            </div>
                            <div className="flex items-center gap-3 text-sm text-white/50 group-hover:text-white/80 transition-colors">
                                <div className="w-8 h-8 rounded-lg glass flex items-center justify-center border-white/5"><MapPin size={14} /></div>
                                <span>{contact.city}</span>
                            </div>
                        </div>

                        <div className="flex gap-2 pt-2">
                            {contact.tags.map(tag => (
                                <span key={tag} className="px-2 py-0.5 rounded-md text-[8px] font-black uppercase tracking-widest bg-white/5 border border-white/10 text-white/40">
                                    {tag}
                                </span>
                            ))}
                        </div>

                        <div className="pt-4 border-t border-white/5 flex gap-2">
                            <button className="flex-1 py-2 glass rounded-xl text-[10px] font-black uppercase tracking-widest hover:bg-white/10 transition-all">Meetings</button>
                            <button className="flex-1 py-2 glass rounded-xl text-[10px] font-black uppercase tracking-widest hover:bg-white/10 transition-all">Sales</button>
                        </div>
                    </div>
                ))}

                {/* Add Contact Card */}
                <div className="border-2 border-dashed border-white/5 rounded-[32px] flex flex-col items-center justify-center gap-4 text-white/20 hover:border-white/10 hover:text-white/40 transition-all cursor-pointer min-h-[300px] hover:bg-white/[0.01]">
                    <div className="w-16 h-16 rounded-full glass flex items-center justify-center">
                        <Plus size={32} />
                    </div>
                    <span className="font-black uppercase text-xs tracking-[0.2em]">Add New Contact</span>
                </div>
            </div>
        </div>
    );
}
