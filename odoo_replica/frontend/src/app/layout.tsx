import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import Link from "next/link";
import {
    LayoutDashboard,
    Users,
    Target,
    ShoppingCart,
    Package,
    Wallet,
    Store,
    CreditCard
} from "lucide-react";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
    title: "Odoo Replica - Premium ERP",
    description: "Next.js & Python driven Odoo Replica",
};

const navItems = [
    { name: "Dashboard", href: "/", icon: LayoutDashboard },
    { name: "CRM", href: "/crm", icon: Target },
    { name: "Sales", href: "/sales", icon: ShoppingCart },
    { name: "Inventory", href: "/inventory", icon: Package },
    { name: "Purchases", href: "/purchases", icon: Wallet },
    { name: "Accounting", href: "/accounting", icon: CreditCard },
    { name: "PoS", href: "/pos", icon: Store },
    { name: "Contacts", href: "/contacts", icon: Users },
];

export default function RootLayout({
    children,
}: Readonly<{
    children: React.ReactNode;
}>) {
    return (
        <html lang="en">
            <body className={inter.className}>
                <div className="flex h-screen overflow-hidden bg-[#0a0a0c]">
                    {/* Sidebar */}
                    <aside className="w-64 glass border-r border-white/5 p-6 flex flex-col gap-4 z-50">
                        <Link href="/" className="text-2xl font-black bg-gradient-to-r from-purple-400 to-teal-400 bg-clip-text text-transparent mb-10 pl-2">
                            ODOO<span className="text-white/20">REPLICA</span>
                        </Link>

                        <nav className="flex flex-col gap-1.5 flex-1">
                            {navItems.map((item) => (
                                <Link
                                    key={item.name}
                                    href={item.href}
                                    className="flex items-center gap-3 p-3 rounded-2xl hover:bg-white/5 transition-all cursor-pointer text-white/50 hover:text-white group"
                                >
                                    <item.icon size={20} className="group-hover:text-odoo-teal transition-colors" />
                                    <span className="font-semibold text-sm">{item.name}</span>
                                </Link>
                            ))}
                        </nav>

                        <div className="mt-auto p-4 glass rounded-2xl border border-white/5 flex items-center gap-3">
                            <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-odoo-purple to-odoo-teal flex items-center justify-center font-bold">A</div>
                            <div className="flex flex-col">
                                <span className="text-xs font-bold text-white">Administrator</span>
                                <span className="text-[10px] text-white/30 uppercase tracking-tighter">Gold Plan</span>
                            </div>
                        </div>
                    </aside>

                    <main className="flex-1 p-8 overflow-auto scrollbar-hide">
                        {children}
                    </main>
                </div>
            </body>
        </html>
    );
}
