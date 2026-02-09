export default function Home() {
    return (
        <div className="flex flex-col gap-8">
            <header>
                <h1 className="text-4xl font-bold tracking-tight text-white mb-2">Welcome Back, Administrator</h1>
                <p className="text-white/60">Here is what's happening in your business today.</p>
            </header>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                <div className="glass-card flex flex-col gap-2">
                    <div className="text-white/50 text-sm font-medium">Total Sales</div>
                    <div className="text-3xl font-bold text-white">$45,231.89</div>
                    <div className="text-xs text-green-400">+20.1% from last month</div>
                </div>
                <div className="glass-card flex flex-col gap-2">
                    <div className="text-white/50 text-sm font-medium">Inventory Value</div>
                    <div className="text-3xl font-bold text-white">$128,430</div>
                    <div className="text-xs text-teal-400">12,403 items in stock</div>
                </div>
                <div className="glass-card flex flex-col gap-2">
                    <div className="text-white/50 text-sm font-medium">Active Leads</div>
                    <div className="text-3xl font-bold text-white">432</div>
                    <div className="text-xs text-purple-400">23 new this week</div>
                </div>
                <div className="glass-card flex flex-col gap-2">
                    <div className="text-white/50 text-sm font-medium">Pending Payments</div>
                    <div className="text-3xl font-bold text-white">12</div>
                    <div className="text-xs text-red-400">5 overdue by 3+ days</div>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div className="glass-card lg:col-span-2">
                    <h2 className="text-xl font-semibold text-white mb-6">Recent Activities</h2>
                    <div className="space-y-4">
                        {[1, 2, 3, 4, 5].map((i) => (
                            <div key={i} className="flex items-center gap-4 p-3 rounded-xl hover:bg-white/5 transition-colors border border-transparent hover:border-white/10">
                                <div className="w-10 h-10 rounded-full bg-gradient-to-br from-purple-500 to-teal-500 flex items-center justify-center font-bold">
                                    {String.fromCharCode(64 + i)}
                                </div>
                                <div className="flex-1">
                                    <div className="text-white font-medium">Sale Order SO{982 + i} Confirmed</div>
                                    <div className="text-white/40 text-sm">Customer: Azure Interior</div>
                                </div>
                                <div className="text-white/60 font-mono text-sm">
                                    $1,200.00
                                </div>
                            </div>
                        ))}
                    </div>
                </div>

                <div className="glass-card">
                    <h2 className="text-xl font-semibold text-white mb-6">Module Shortcuts</h2>
                    <div className="grid grid-cols-2 gap-4">
                        {["CRM", "Sales", "Inventory", "Invoice", "Purchase", "PoS"].map((name) => (
                            <div key={name} className="aspect-square glass rounded-2xl flex flex-col items-center justify-center gap-2 hover:scale-105 transition-transform cursor-pointer">
                                <div className="w-8 h-8 rounded-lg bg-white/10" />
                                <span className="text-sm font-medium">{name}</span>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        </div>
    );
}
